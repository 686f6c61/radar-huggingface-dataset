# loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `openbmb/MiniCPM-V-4.7-35B-A3B-gguf` (concretamente la cuantización `Q4_K_M`). No es un modelo entrenado por el autor: es un artefacto de portabilidad que traduce los pesos originales de MiniCPM-V 4.7 a un runtime propio de AMD, orientado a GPUs Strix Halo (APUs Ryzen AI Max con memoria unificada).

El modelo subyacente es MiniCPM-V 4.7, un modelo multimodal de tipo Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo `35B-A3B`), lo que reduce de forma notable el coste de cómputo por token frente a un denso de 35B. La relevancia de esta ficha concreta es de infraestructura: permite ejecutar el modelo en hardware AMD con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y el autor publica mediciones comparativas frente a llama.cpp ROCm.

El paquete se generó con `loom-port` (sin LLM en el bucle) y se publica como borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port` para funcionar. El tamaño del repositorio es de 0,1 GB, coherente con un artefacto de programas y metadatos, no con los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (según el sufijo `35B-A3B` del modelo base; detalles internos del transformer no disponibles) |
| Parametros totales | 35B |
| Parametros activos | ~3B (según el sufijo `A3B`) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (única incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base, MiniCPM-V 4.7 35B-A3B, emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que sitúa su coste de inferencia en el rango de un modelo de 3B denso mientras conserva la capacidad de un modelo grande. Es un modelo multimodal en origen: la model card del paquete Loom indica explícitamente que el modelo upstream admite entrada de imagen, aunque el runtime Loom no la soporta.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay información sobre innovaciones concretas (atención lineal, decodificación especulativa, cabezas MTP): la model card señala que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificación especulativa figura como no aplicable en las mediciones.

El artefacto publicado no modifica los pesos: `loom-port` genera programas `.loom` a partir del GGUF original mediante traducción automática, sin intervención de un LLM en el proceso.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por petición (valor del preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).
- Multilingüismo: no disponible (los idiomas del paquete no están declarados).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que cualquier cliente existente puede conectarse sin cambios de código. El límite de 40.960 tokens permite mantener conversaciones largas en memoria.
- Procesamiento de documentos extensos en local: con 40.960 tokens de contexto y un prefill medido de 1.256,9 tok/s a 32k, es viable resumir o extraer información de informes de decenas de miles de tokens sin salir del equipo.
- Prototipado de aplicaciones de IA con API OpenAI: al replicar `/v1/chat/completions`, se puede desarrollar y probar código contra el servidor local y cambiar después a un proveedor en la nube cambiando únicamente la URL base.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología y mediciones frente a llama.cpp ROCm, lo que lo convierte en una referencia útil para equipos que comparan motores de inferencia sobre la misma GPU y el mismo GGUF.
- Inferencia privada en entornos sin acceso a la nube: al ejecutarse íntegramente en hardware local con pesos Q4_K_M, encaja en escenarios con requisitos de confidencialidad de datos.
- Investigación sobre cuantización y portabilidad: al ser un port automático de un GGUF Q4_K_M, sirve como caso de estudio de fidelidad numérica entre motores (la model card incluye puertas de corrección como `golden`, `compare` y `kl`, aunque sin evidencia registrada).
- Servicio de un solo usuario con baja concurrencia: el preset admite 1 petición concurrente, adecuado para uso interactivo individual más que para servicio multiinquilino.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), medido en AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 78,6 | +8 % |
| Decode tok/s, contexto 2k | 75,6 | +7 % |
| Decode tok/s, contexto 32k | 53,3 | -9 % |
| Prefill tok/s, documento 1k | 1525,8 | +11 % |
| Prefill tok/s, documento 2k | 1751,6 | +24 % |
| Prefill tok/s, documento 8k | 1784,1 | +21 % |
| Prefill tok/s, documento 16k | 1534,4 | +15 % |
| Prefill tok/s, documento 32k | 1256,9 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología declarada: medianas de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajuste en ninguno de los dos motores. Argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-20 en el runner X2-LA03-S02-D03. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia registrada en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35B parámetros totales en Q4_K_M, el peso de los pesos ronda los 20 GB; el presupuesto de memoria debe cubrir además la caché KV para 40.960 tokens de contexto, que no está cuantificada en la información disponible.
- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), donde se han realizado todas las mediciones publicadas, con un límite de potencia de 85 W.
- GPU recomendadas: el paquete está dirigido a AMD Strix Halo mediante el runtime Loom (`--device=amdgpu://`). No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- GPU de consumo: no disponible; no se indica compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom`) y descarga de artefactos con `loom-fetch`. Requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` mientras no se publique una versión de hrx-loom que incluya esa revisión; la versión publicada hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.
- Ajustes recomendados en la model card: `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: decode de 78,6 tok/s con prompt corto y 53,3 tok/s a 32k de contexto; prefill entre 1.256,9 y 1.784,1 tok/s según longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (MiniCPM-V 4.7 35B-A3B, Loom) | 35B totales, ~3B activos | 40.960 tokens | Loom (`.loom` + `model.json`) sobre GGUF Q4_K_M | MIT | Hugging Face, borrador de runtime |
| openbmb/MiniCPM-V-4.7-35B-A3B-gguf | 35B totales, ~3B activos | no disponible | GGUF | MIT | Hugging Face, modelo base |
| llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF | 35B totales, ~3B activos | 65.536 configurado en el benchmark (`-c 65536`) | GGUF + llama.cpp | MIT (modelo) | Disponible |

La comparación relevante no es de calidad de modelo, sino de motor de inferencia: Loom gana entre un 7 % y un 24 % en prefill y entre un 7 % y un 8 % en decode con contexto corto o de 2k, pero pierde un 9 % en decode a 32k de contexto. No hay datos de calidad comparada con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales de ~30B) en la información disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system (`cffb8e5e85`) y necesitan una compilación de `loom-serve` desde el commit `85a695125d` de `loom-port`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, y el propio autor recomienda sustituir `loom-serve` por la compilación indicada.
- Sin evidencia de corrección numérica registrada: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay confirmación publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo upstream es multimodal, el runtime Loom no admite entrada de imagen. No debe usarse este paquete para tareas de visión.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición, según el preset.
- Tool calling y modo de razonamiento sin determinar: no hay confirmación de que funcionen en este runtime.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero las condiciones del modelo base deben verificarse en su repositorio original.
- Idiomas soportados no declarados: no hay garantía documentada de cobertura multilingüe en este paquete.
- Sesgos y riesgo de alucinación: no hay información específica publicada para este paquete; son riesgos propios del modelo base y deben evaluarse antes de usarlo en producción.
- Medición de rendimiento en un único tipo de hardware (Strix Halo a 85 W) y con runners que varían entre sesiones; los márgenes de ±3 % se consideran empate.
- El repositorio ocupa 0,1 GB, por lo que los pesos GGUF no están incluidos en el paquete: es necesario descargar el checkpoint base o usar `loom-fetch`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50620064511): https://github.com/loom-fun/loom-port/actions/runs/50620064511
