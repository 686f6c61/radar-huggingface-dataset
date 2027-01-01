# MichaelAnthony/MapleSyrup-BloodLLM

## Resumen

MapleSyrup-BloodLLM es un paquete de inferencia local distribuido por MichaelAnthony que combina los pesos cuantizados de Qwen4-35B-A3B (un modelo MoE de Qwen) con un motor propietario denominado BloodLLM, un gateway HTTP compatible con la API de OpenAI y controles de terminal sin conexión (MapleCtl). El objetivo declarado es ejecutar generación de texto en GPU AMD (Radeon AI PRO R9700) mediante Vulkan, con decodificación especulativa usando el checkpoint DFlash2 (tamaño de bloque 8) y un respaldo de predicción multi-token (MTP).

Los pesos publicados suman 37,52 GB repartidos en tres ficheros: `target.gguf` (36,01 GB, conversión Q4_K_M de Qwen4-35B-A3B), `dflash2.pack` (222,66 MB, borrador para decodificación especulativa) y `mtp.gguf` (1,29 GB, respaldo MTP). Los metadatos del Hub indican 55.518.065.792 parámetros totales en los pesos, lo que encaja con un MoE con un número reducido de parámetros activos por token.

Su relevancia es acotada: no es un modelo nuevo, sino una receta de despliegue concreta para hardware AMD con Vulkan, con un ecosistema de CLI y servicio systemd propio. La información publicada no detalla la licencia, los idiomas soportados ni resultados de evaluación, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B; detalle interno no disponible) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | prefijo A3B del modelo base (aproximadamente 3.000 millones; cifra exacta no disponible) |
| Longitud de contexto | Hasta 262.144 tokens según la configuración documentada (`--ctx-size 262144`); por defecto 8.192 |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix) en el fichero principal; MTP en GGUF; borrador DFlash2 en formato `.pack` (DF2P) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el repositorio (remite a `models/PROVENANCE.md` para licencias de origen) |
| Formato de pesos | GGUF, `.pack` (DF2P) y MTP GGUF; binarios Windows x64 y Linux x86-64 |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es la arquitectura de despliegue: sobre el modelo Qwen4-35B-A3B cuantizado en Q4_K_M se añade decodificación especulativa con un borrador DFlash2 (bloque de 8 tokens) y un respaldo de predicción multi-token (MTP). El borrador proviene de un checkpoint distinto, incoai/Qwen3.8-Flash-Next-DFlash2, convertido para este motor; el autor indica explícitamente que el nombre diferente del modelo es intencional.

El motor BloodLLM se ejecuta como worker nativo con un gateway HTTP en loopback (puerto 18095) compatible con los endpoints `/health`, `/v1/models` y `/v1/chat/completions` al estilo OpenAI. El servicio `hyperloom-live` incluye un planificador en Python que mide el rendimiento de Hyperloom (versión 1.3.0) cuando la GPU está inactiva, con comprobaciones de digest de todos los ficheros al arrancar. La configuración documentada contempla cuatro slots con contexto de 8.192 tokens y pool de contexto compartido entre slots.

## Capacidades

- Generación de texto conversacional mediante la API `/v1/chat/completions` (formato de mensajes tipo OpenAI), ampliable a endpoints compatibles.
- Decodificación especulativa con borrador DFlash2 y bloque de 8, que acelera la generación sobre el modelo objetivo.
- Respaldo automático de predicción multi-token (MTP) cuando el borrador no está disponible.
- Control de slots concurrentes y de la ventana de contexto por línea de comandos (`--slots`, `--ctx-size`).
- Terminal offline MapleCtl con seis páginas (Inicio, Motor, Modelo, Hyperloom, Plan y Logs) para inspeccionar y simular la configuración sin GPU ni modelo.
- Planificador Hyperloom con monitorización en vivo de temperatura, memoria y utilización en GPU AMD Radeon AI PRO R9700.
- Servicio systemd opcional en Linux para ejecución desatendida.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y pipeline de text-generation.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso específicas más allá de lo que herede del modelo base.

## Casos de uso

- Despliegue local en estación de trabajo AMD: ejecutar un MoE de ~55.000 millones de parámetros totales con cuantización Q4_K_M en una Radeon AI PRO R9700 usando Vulkan, sin depender de CUDA ni de proveedores en la nube.
- Inferencia con API compatible con OpenAI: el gateway en `127.0.0.1:18095` permite reutilizar clientes existentes (`/v1/chat/completions`) y sustituir un backend remoto por uno local con cambios mínimos de configuración.
- Evaluación de decodificación especulativa: el par objetivo más borrador DFlash2 (bloque 8) permite medir la ganancia de throughput de la decodificación especulativa frente al uso del respaldo MTP en una misma GPU.
- Demostración y formación sin GPU: MapleCtl permite recorrer las seis páginas y simular la carga de borradores y el lanzamiento de Hyperloom sin abrir ficheros de modelo ni contactar con el servicio en vivo, útil para documentar la configuración del sistema.
- Benchmarking automatizado en tiempos muertos: el planificador Hyperloom lanza mediciones cuando la GPU está inactiva, lo que permite reunir series de rendimiento sin interferir con el tráfico de producción del gateway.
- Integración en pipelines locales de generación de texto: con `plan --json` se obtiene una lista de argumentos revisable, facilitando la generación de configuraciones reproducibles para scripts de despliegue.
- Servicio persistente en Linux: el servicio systemd opcional arranca el motor, verifica todos los digests (37,52 GB de lectura inicial) y mantiene cuatro slots con 8.192 tokens de contexto por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni latencia o throughput medidos; enumera como recursos los ficheros de procedencia (`PROVENANCE.md`) y los hashes SHA-256 de modelos y release.

## Requisitos de hardware

- GPU de referencia: AMD Radeon AI PRO R9700 con driver Vulkan funcional (requisito explícito para Hyperloom en vivo).
- VRAM: no disponible como cifra declarada. Como referencia, los pesos del objetivo en Q4_K_M ocupan 36,01 GB, a los que se suman 222,66 MB del borrador y 1,29 GB del fichero MTP; el pool de contexto y los cuatro slots por defecto añaden memoria adicional no cuantificada en la documentación.
- Almacenamiento: 37,52 GB para los tres ficheros de modelo, más los binarios del motor y el archivo `models/*` y `licenses/*`.
- Requisitos del sistema en Linux: x86-64, glibc 2.38 o superior, Python 3.10+ y CLI `hf` para la descarga; acceso al nodo de render de la GPU y sensores legibles de temperatura, memoria y utilización.
- Capacidad máxima declarada: 32 slots y contexto de 262.144 tokens "donde la memoria lo permita", con pool de contexto compartido entre slots.
- Despliegue: worker nativo BloodLLM (`bllm`/`bllm.exe`), gateway HTTP en loopback, MapleCtl como frontal, planificador Python `hyperloom-live/scheduler.py` y servicio systemd opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No hay documentación de ejecución en GPU de consumo (RTX, Radeon de gama de consumo); el único hardware citado es la R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MapleSyrup-BloodLLM (este paquete) | 55.518.065.792 totales (MoE A3B) | Hasta 262.144 tokens configurados | BloodLLM + Vulkan (AMD) | No disponible | Repositorio Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | MoE A3B (origen de este paquete) | No disponible | Según ecosistema Qwen | No disponible en esta ficha | Modelo base citado |
| loom-fun/Qwen4-35B-A3B-GGUF | MoE A3B | No disponible | GGUF (llama.cpp y afines) | No disponible | Conversión GGUF citada |
| incoai/Qwen3.8-Flash-Next-DFlash2 | No disponible | No disponible | DFlash2 (borrador especulativo) | No disponible | Checkpoint citado |

La comparativa con alternativas de terceros de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio; las condiciones de uso comercial dependen de `models/PROVENANCE.md` y de las licencias del modelo base Qwen4-35B-A3B, no verificables con la información disponible.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación inherente a un modelo de lenguaje generativo; no hay evaluación publicada que lo acote.
- El gateway HTTP se documenta como listener sin autenticación; el propio autor advierte de mantenerlo en loopback para evitar exposición.
- El hardware objetivo es una GPU AMD profesional concreta (R9700) y driver Vulkan; en otras GPU AMD o en NVIDIA no hay soporte documentado.
- El arranque del servicio lee y verifica los 37,52 GB completos, lo que implica un tiempo de inicialización no cuantificado.
- El borrador DFlash2 proviene de un modelo distinto al objetivo (`Qwen3.8-Flash-Next-DFlash2`), por lo que la aceptación de la decodificación especulativa puede variar y debe medirse en el caso concreto de uso.
- La documentación no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento, lo que limita la evaluación técnica.
- Repositorio sin descargas ni valoraciones en el momento de la consulta; no hay evidencia pública de despliegue en producción.
- La ventana de 262.144 tokens es una capacidad configurable del motor ("donde la memoria lo permita"), no una longitud de contexto verificada del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM
- Descarga Windows x64 (ZIP): https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/MapleSyrup-Windows-x64.zip?download=true
- Descarga Linux x86-64 (tar.gz): https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/MapleSyrup-Linux-x86_64.tar.gz?download=true
- Código fuente de MapleCtl 0.2.0: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/MapleCtl-0.2.0-source.zip?download=true
- Planificador Hyperloom (directorio): https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/tree/main/hyperloom-live
- Pesos objetivo `target.gguf`: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/models/target.gguf?download=true
- Borrador `dflash2.pack`: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/models/dflash2.pack?download=true
- Respaldo `mtp.gguf`: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/resolve/main/models/mtp.gguf?download=true
- Procedencia y licencias de modelos: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/blob/main/models/PROVENANCE.md
- Hashes de modelos: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/blob/main/models/SHA256SUMS
- Hashes de release: https://huggingface.co/MichaelAnthony/MapleSyrup-BloodLLM/blob/main/SHA256SUMS
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión GGUF de referencia: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Checkpoint borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
