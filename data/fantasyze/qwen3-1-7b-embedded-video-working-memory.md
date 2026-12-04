# Fantasyze/Qwen3-1.7B-Embedded-Video-Working-Memory

## Resumen

`Fantasyze/Qwen3-1.7B-Embedded-Video-Working-Memory` es un trabajo de investigacion publicado por Adam Latrous (bajo el handle Fantasyze) que demuestra como incrustar una memoria de trabajo visual de video de tamano sub-megabyte dentro de un LLM de texto congelado, en concreto `Qwen/Qwen3-1.7B`. No se trata de un modelo nuevo entrenado de forma convencional, sino de una suite experimental que acopla una pequena cabeza `ConvGRU` (268.304 parametros, 524 KiB) a un `Qwen3-1.7B` en BF16 sin vision pretraining, sin adaptadores LoRA y sin OCR. El objetivo es procesar viewports RGB sin comprimir (`uint8[420, 760, 3]`) a velocidad sub-milisegundo en GPU, evitando los cuellos de botella de los pipelines de computer-use basados en ViT/SigLIP (300 MB - 1.35 GB) o en bucles OCR en CPU (34,40 ms por frame de 760x420).

El modelo base es `Qwen3-1.7B`, un transformer denso de 1.700 millones de parametros con ventana de contexto de 32.768 tokens, publicado por el equipo Qwen de Alibaba. Sobre esa base congelada, el autor anade un stem convolucional recurrente que transforma cada frame en un conjunto reducido de tokens visuales (48 patches max-pooled) inyectados en el espacio de embeddings del LLM. La relevancia actual del trabajo reside en su enfoque de eficiencia extrema para agentes que operan interfaces graficas: ingest de frame en 0,78 ms, ciclo visual completo en 30,43 ms y lookahead de 2 frames en 2,05 ms dentro de VRAM, todo con estado oculto volatil que se reinicia deterministicamente sin escrituras a disco.

El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos no estan subidos o son meramente referenciales. La licencia declarada es MIT. El pipeline declarado es `image-text-to-text`, aunque tecnicamente el LLM subyacente es solo texto y la componente visual es un modulo externo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) congelado + stem `ConvGRU` (268.304 parametros) para memoria visual |
| Parametros totales | 1.700 millones (LLM base) + 268.304 (stem visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | BF16 para el LLM base; el stem opera en BF16. No se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el LLM base soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se referencia PyTorch como libreria) |

## Arquitectura y entrenamiento

La arquitectura combina un LLM de texto congelado (`Qwen3-1.7B`, 28 bloques transformer, BF16) con un stem convolucional recurrente `ConvGRU` de 268.304 parametros (524,03 KiB) que procesa frames RGB crudos de 420x760x3. El stem se entrena desde cero sin vision pretraining ni LoRA, y proyecta cada frame en 48 tokens espaciales max-pooled (6x8) que se inyectan en el espacio de embeddings de Qwen3. El estado oculto `H_t` tiene forma `[1, 64, 53, 95]` (629,38 KiB en BF16) y reside estrictamente en VRAM, reiniciandose via `clear_memory()` sin escrituras a disco.

El entrenamiento del stem se realiza en 150 pasos scratch (~98 s) partiendo de un `ConvGRU` en blanco, alcanzando mas del 85% de reconocimiento exacto de estados terminales en 5 temas no vistos, frente al 25% de azar a 0 pasos. El autor documenta tres leyes de ingenieria clave: (1) el underflow del softmax espacial en BF16 con texto UI disperso (menos del 0,3% de pixeles activos) se resuelve con 48 tokens espaciales max-pooled; (2) la saturacion de la self-attention congelada en BF16 por desajuste de norma (L2 = 45,25 del stem frente a L2 = 1,53 de `embed_tokens`, 29,5x de desajuste) se corrige con alineacion RMS/init (`sigma_embed`); (3) el lavado de senal en fondos oscuros (98% de pixeles casi cero) se evita con `BatchNorm2d + AdaptiveMaxPool2d + Pre-Pos LayerNorm`. Tambien se documenta un limite de sobreescritura espacial cuando glifos de alto contraste se dibujan en las mismas coordenadas en frames consecutivos, lo que motiva un ring-buffer de 4 frames (192 tokens, 768 KiB) en la KV-cache causal nativa de Qwen3.

## Capacidades

- Ingesta de frames RGB de 760x420 directamente desde RAM sin compresion ni codificacion intermedia, a 0,78 ms por frame en una RTX 3090 (1,618 GMACs / 3,24 GFLOPs).
- Memoria de trabajo visual a corto plazo mediante `ConvGRU` con estado oculto en VRAM (629,38 KiB) y reinicio deterministico.
- Reconocimiento de estados terminales de UI en 5 temas no vistos con mas del 85% de exactitud tras 150 pasos de entrenamiento scratch.
- Lookahead visual de 2 frames (imaginacion de transiciones de pixel) en 2,05 ms dentro de VRAM, con 64/64 aciertos en un conjunto held-out no visto en 32,90 ms totales.
- Pipeline `image-text-to-text` declarado, aunque la componente de lenguaje es el Qwen3-1.7B estandar (sin vision nativa).
- Soporte de tool calling y function calling heredado del LLM base Qwen3-1.7B (no verificado en esta integracion).
- Capacidades multilingues heredadas del LLM base (no detalladas en la model card).
- Modo "thinking" heredado de Qwen3 (etiquetas think), no verificado en este acoplamiento.
- Integracion con sandbox de codigo `ImagineBox` para reproduccion end-to-end segura.

## Casos de uso

- Agentes de computer-use en entornos de escritorio: el modelo permite ingerir el viewport de la pantalla a 0,78 ms por frame e inyectar 48 tokens visuales en el contexto del LLM, habilitando bucles de percepcion-accion por debajo de 31 ms sin depender de ViT externos ni OCR en CPU.
- Automatizacion de interfaces de terminal: el stem reconoce estados terminales en 5 temas distintos con mas del 85% de exactitud, adecuado para agentes que monitorizan consolas y reaccionan a cambios de estado sin leer texto mediante OCR.
- Investigacion en world models para UI: el lookahead de 2 frames (2,05 ms) permite predecir transiciones visuales de la interfaz, util para planificacion de acciones y simulacion de efectos antes de ejecutarlas.
- Prototipado de memoria de trabajo visual en LLMs congelados: sirve como banco de pruebas reproducible (150 pasos, ~98 s) para estudiar como inyectar percepcion visual en modelos de texto sin reentrenar el LLM.
- Sistemas locales de bajo consumo: al residir el estado en VRAM y no escribir a disco, encaja en pipelines de IA local con requisitos estrictos de volatilidad y privacidad (por ejemplo, agentes que operan ventanas con datos sensibles).
- Evaluacion de tecnicas de alineacion de normas (RMS/init) en modelos congelados: el trabajo documenta como corregir la saturacion de self-attention en BF16, aplicable a otros acoplamientos de modulos externos a LLMs congelados.
- Sandbox de codigo con percepcion visual: combinado con `ImagineBox`, permite agentes que observan la salida grafica de un sandbox y razonan sobre ella sin OCR.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Ingesta de frame RGB 760x420 | 0,78 ms | RTX 3090, 1,618 GMACs / 3,24 GFLOPs |
| Ciclo visual end-to-end Qwen3-1.7B | 30,43 ms | Incluye LLM; mas rapido que OCR CPU solo |
| OCR CPU de referencia (760x420) | 34,40 ms | Baseline comparativo |
| Reconocimiento de estado terminal (5 temas no vistos) | 85,0%+ | 150 pasos scratch, ~98 s |
| Azar a 0 pasos | 25,0% | Baseline |
| Lookahead de 2 frames | 2,05 ms | Dentro de VRAM |
| Held-out PASS (64/64) | 100,0% | 32,90 ms totales |
| Tamano del stem | 524,03 KiB / 268.304 parametros | `ConvGRU` en blanco |
| Estado oculto `H_t` | 629,38 KiB BF16 | `[1, 64, 53, 95]` en VRAM |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el LLM base: aproximadamente 3,4 GB en BF16 para los 1.700 millones de parametros, mas overhead de KV-cache y activaciones.
- VRAM adicional para el stem visual: 524,03 KiB de parametros mas 629,38 KiB de estado oculto `H_t`, mas el ring-buffer de 4 frames (768 KiB).
- GPU de referencia en el paper: NVIDIA RTX 3090 (24 GB), que ejecuta el ciclo completo en 30,43 ms.
- Cabe en GPUs consumer: si, en RTX 3090, RTX 4090, RTX 4080 y probablemente en GPUs con 8 GB o mas en BF16 (no verificado en la model card).
- Opciones de despliegue: PyTorch (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,78 ms por frame en ingesta, 30,43 ms por ciclo visual completo, 2,05 ms por lookahead de 2 frames en RTX 3090.
- Almacenamiento: el repo de Hugging Face ocupa 0.0 GB, por lo que los pesos podrian no estar disponibles para descarga directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fantasyze/Qwen3-1.7B-Embedded-Video-Working-Memory | 1,7 B + 268 K | 32.768 | ConvGRU sub-MB sobre LLM congelado | MIT | Repo 0.0 GB, pesos no verificados |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 | Solo texto, sin vision | Apache 2.0 | Publico en HF |
| Pipelines ViT/SigLIP para computer-use | 300 MB - 1,35 GB (vision) | Variable | ViT/SigLIP + LLM | Variable | Multiples opciones |
| OCR en CPU + LLM de texto | Depende del LLM | Depende del LLM | OCR (34,40 ms/frame) | Variable | Multiples opciones |

La comparativa directa con modelos de la misma categoria es limitada porque este trabajo no es un modelo generativo nuevo sino un acoplamiento experimental. Frente a `Qwen3-1.7B` base, anade percepcion visual de bajo coste; frente a pipelines ViT/SigLIP, reduce el coste de vision de cientos de MB a 524 KiB y de decenas de ms a 0,78 ms; frente a OCR en CPU, elimina el cuello de botella de 34,40 ms por frame.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0.0 GB y 0 descargas: los pesos pueden no estar efectivamente publicados o ser solo referenciales.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El limite de sobreescritura espacial del `ConvGRU` (10,0% frente a 12,5% de azar) hace que glifos de alto contraste dibujados en las mismas coordenadas en frames consecutivos se pierdan; se mitiga con un ring-buffer de 4 frames, pero persiste como limitacion estructural.
- El reconocimiento de estados terminales se limita a 5 temas evaluados; la generalizacion a otras interfaces, resoluciones o temas no esta documentada.
- No hay vision pretraining ni LoRA: el stem se entrena desde cero en 150 pasos, lo que limita la riqueza semantica de la representacion visual.
- El estado oculto es volatil por diseno (`clear_memory()`), lo que impide persistencia de memoria entre sesiones sin mecanismos externos.
- La licencia MIT es permisiva para uso comercial, pero el LLM base `Qwen3-1.7B` tiene su propia licencia (Apache 2.0) que debe respetarse por separado.
- No se documentan cuantizaciones alternativas a BF16 ni soporte para despliegue en vLLM, llama.cpp u Ollama, lo que limita su adopcion en produccion.
- El pipeline declarado `image-text-to-text` puede inducir a error: el LLM subyacente es solo texto y la componente visual es un modulo externo entrenado de forma independiente.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar calidad de razonamiento o codigo con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Fantasyze/Qwen3-1.7B-Embedded-Video-Working-Memory
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo y suite de benchmarks: https://github.com/fantahub/Embedded-Video-Working-Memory
- Presentacion interactiva (9 slides): https://fantahub.github.io/Embedded-Video-Working-Memory/
- Sandbox de codigo `ImagineBox`: https://github.com/fantahub/ImagineBox-Emulated-End-to-End-safe-sandbox
