# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada y adaptada del modelo Qwen4-35B-A3B de Qwen (Alibaba) para ejecutarse en la NPU del SoC Axera AX8860 mediante un fork de llama.cpp con soporte ggml-axera. El paquete lo publica AXERA-TECH e incluye los pesos en GGUF (expertos en NVFP4, resto en BF16), el codificador visual en BF16, binarios de llama.cpp para el board y los kernels de NPU con sus pesos asociados.

El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos y 8 activos por token, con una longitud de contexto maxima de 262.144 tokens y capacidad de entrada de texto e imagen. La relevancia de esta publicacion es que demuestra inferencia local de un MoE de gran tamano sobre hardware de borde (edge) con aceleracion NPU, con velocidades medidas de 46,8 tokens/s en decodificacion y hasta 2.681 tokens/s en prefill.

El repositorio ocupa 70,8 GB y el GGUF principal pesa 47,3 GB. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal GDN y atencion dispersa; 256 expertos, 8 activos por token |
| Parametros totales | 56.376.731.520 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 8 expertos de 256 por token (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | Hasta 262.144 tokens (configurable via `-c`; `run.sh` usa 32.768 por defecto) |
| Tipos de cuantizacion | GGUF con expertos NVFP4 (tensores `.scale` adjuntos) y resto BF16; en NPU, expertos y proyecciones GDN en NVFP4, resto en FP8 |
| Idiomas soportados | No disponible en la model card (se mencionan pruebas en ingles, chino, codigo y matematicas) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4.gguf`, 47,3 GB) + `mmproj-qwen4-35b-a3b-bf16.gguf` (903 MB) + ficheros NPU (`qwen4exp-banks.bin` 19,5 GB, `qwen4exp-gdn-nvfp4.bin` 566 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 256 expertos y 8 activos por token, combinado con atencion lineal (GDN, Gated Delta Network) y atencion dispersa. La distribucion de AXERA-TECH no modifica la arquitectura, sino que cuantiza los expertos a NVFP4 con tensores de escala adjuntos y mantiene el resto de pesos en BF16 en el GGUF; en la NPU, las proyecciones de expertos y de atencion lineal se sirven en NVFP4 y el resto en FP8 desde los ficheros de `kernels/`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card se centra en la ejecucion sobre AX8860. La innovacion tecnica destacable es el soporte de decodificacion especulativa con la cabeza MTP (Multi-Token Prediction) del propio modelo: propone 2 tokens adicionales por paso y el modelo principal verifica 3 posiciones simultaneamente, con tasas de aceptacion del 52-73% y aceleraciones de 1,21x a 1,43x. El GGUF con expertos NVFP4 solo lo carga correctamente el fork de llama.cpp incluido; el llama.cpp upstream no lo soporta.

## Capacidades

- Generacion de texto conversacional en modo chat y completado.
- Entrada multimodal de imagen mediante el codificador visual `mmproj-qwen4-35b-a3b-bf16.gguf` (probado con entradas de imagen en el servidor).
- Razonamiento y matematicas: el benchmark MTP reporta 65,9 tokens/s en tareas de matematicas, lo que indica uso en dominios de razonamiento.
- Generacion de codigo: 65,3 tokens/s con MTP y 70% de tasa de aceptacion en la prueba de codigo.
- Multilingue: se han verificado pruebas en ingles, chino, codigo y matematicas (lista completa de idiomas no disponible).
- Servidor compatible con la API de OpenAI (`llama-server`), con reutilizacion de cache KV en conversaciones multi-turno.
- Modo de razonamiento: el servidor arranca con `--reasoning off` por defecto; el modelo dispone de etiquetas think segun la model card, aunque no se detalla su comportamiento.
- Decodificacion especulativa MTP opcional en `llama-server` (`--spec-type draft-mtp`, activada por defecto en `run.sh -s`).

## Casos de uso

- Asistente conversacional local en dispositivos de borde: con contexto configurable hasta 262.144 tokens y decodificacion de 42-47 tokens/s, el modelo puede mantener conversaciones multi-turno con historial largo en un SoC AX8860 sin depender de la nube.
- Analisis de imagenes en el borde: el codificador visual en BF16 permite describir o razonar sobre imagenes subidas al servidor (`sh run.sh -i bus.jpg "Describe this image." 256`), util en inspeccion industrial o asistencia de campo.
- Generacion de codigo asistida en entornos aislados: con 65,3 tokens/s con MTP y 70% de aceptacion especulativa, es adecuado para autocompletado y generacion de fragmentos en entornos sin acceso a internet.
- Procesamiento de documentos largos: prefill de 2.007 tokens/s a 32k y contexto de hasta 262.144 tokens permiten resumir o responder preguntas sobre contratos, informes o expedientes extensos.
- Razonamiento matematico y tutorizacion: el rendimiento en matematicas (65,9 tokens/s con MTP, 73% de aceptacion) lo hace apto para resolver problemas paso a paso en aplicaciones educativas.
- Servidor OpenAI-compatible para integracion con herramientas existentes: `llama-server` expone endpoints compatibles con OpenAI, de modo que clientes y frameworks ya desarrollados pueden apuntar al dispositivo AX8860 sin cambios de codigo.
- Inferencia en hardware embebido con presupuesto energetico limitado: al ejecutarse en la NPU del AX8860 (4 nucleos en exclusiva), encaja en despliegues de borde como robots, camaras inteligentes o equipos medicos portatiles.

## Benchmarks y rendimiento

Rendimiento medido por el autor en el AX8860 (mediana de 3 ejecuciones, `sh bench.sh`, MTP desactivado):

| Prompt | Tokens de prompt | Tiempo de prompt | Prefill (tokens/s) | Decode (tokens/s) |
|---|---:|---:|---:|---:|
| Corto | 5 | 0,16 s | — | 46,8 |
| 4k | 3.908 | 1,46 s | 2.681 | 43,8 |
| 8k | 7.816 | 3,03 s | 2.583 | 42,6 |
| 32k | 30.936 | 15,42 s | 2.007 | 42,3 |

Comparativa de MTP (servidor, `-c 8192`, temperatura 0, mediana de 3 ejecuciones):

| Escenario | MTP off (tokens/s) | MTP on (tokens/s) | Aceleracion | Aceptacion |
|---|---:|---:|---:|---:|
| Ingles | 45,9 | 57,9 | 1,26x | 58% |
| Codigo | 46,0 | 65,3 | 1,42x | 70% |
| Chino | 45,8 | 55,5 | 1,21x | 52% |
| Matematicas | 46,2 | 65,9 | 1,43x | 73% |

Pico con MTP: 71,2 tokens/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Axera AX8860 con NPU; verificado con SDK V0.9.0. No hay soporte para GPU de escritorio en esta distribucion.
- Memoria de NPU: el KV de atencion dispersa consume aproximadamente 5,2 MiB por cada 256 tokens (0,65 GiB con 32.768 tokens; 5,2 GiB con 262.144). El MTP anade unos 1 GiB adicionales de memoria de NPU cuando esta activado.
- Almacenamiento: repositorio de 70,8 GB; GGUF principal de 47,3 GB, codificador visual de 903 MB y pesos NPU de 19,5 GB + 566 MB.
- No cabe en GPU de consumo (RTX 4090, etc.) ni se ha disenado para ello: los kernels y binarios son especificos del board.
- Despliegue: fork de llama.cpp con `ggml-axera` incluido en `bin/`; scripts `run.sh` (inferencia, chat, servidor) y `bench.sh` (benchmark). El servidor usa `llama-server` con `-np 1` y toma la NPU en exclusiva (4 nucleos).
- Latencia y throughput: prefill de 2.681 tokens/s (4k) a 2.007 tokens/s (32k); decode de 42,3 a 46,8 tokens/s sin MTP y hasta 71,2 tokens/s con MTP. La primera o segunda ejecucion tras el arranque es mas lenta si la tabla de embeddings n-gram del GGUF no esta en la cache de paginas del sistema.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio Qwen4-35B-A3B en su version original (sin cuantizar) es el modelo base, pero no se han publicado en esta ficha cifras de rendimiento de esa version ni de alternativas MoE comparables (por ejemplo, de otros fabricantes) que permitan una comparativa rigurosa. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AX8860-llama.cpp | 56,4B totales (metadatos), MoE 256 expertos / 8 activos | 262.144 | No disponible | Hugging Face (AXERA-TECH) |
| Qwen/Qwen4-35B-A3B (base) | No disponible en esta ficha | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en AX8860 con el fork de llama.cpp incluido; el llama.cpp upstream no carga el GGUF con expertos NVFP4.
- Licencia no declarada en la informacion disponible: antes de un uso comercial es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B y de los componentes de AXERA-TECH.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; como todo LLM, puede generar contenido incorrecto con apariencia plausible.
- Idiomas: la lista completa de idiomas soportados no esta disponible; las pruebas documentadas se limitan a ingles, chino, codigo y matematicas.
- MTP y reproducibilidad: con MTP activado, la salida no es identica token a token a la de MTP desactivado aunque la temperatura sea 0; la aceleracion varia unos puntos porcentuales entre ejecuciones.
- MTP solo esta soportado en `llama-server`; `llama-completion` y `llama-mtmd-cli` no lo admiten.
- El servidor arranca con el razonamiento desactivado (`--reasoning off`); hay que activarlo explicitamente si se necesita.
- La NPU se toma en exclusiva (4 nucleos) y el servidor se limita a `-np 1`, por lo que no hay paralelismo de peticiones dentro de un mismo dispositivo.
- El tiempo de prefill crece con la longitud del historial; la primera ejecucion tras el arranque puede ser mas lenta por la cache de paginas del sistema.
- Los scripts descargados de Hugging Face no tienen permiso de ejecucion; deben invocarse con `sh`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
