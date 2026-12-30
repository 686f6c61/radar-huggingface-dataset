# 999Cirno999/MiniCPM5-1B-CoT-Summary

## Resumen

MiniCPM5-1B-CoT-Summary es un modelo especializado de 1.080.632.832 parametros (1,08B) desarrollado por el usuario 999Cirno999, obtenido mediante fine-tuning supervisado completo (SFT) sobre `openbmb/MiniCPM5-1B-SFT`. Su tarea no es el razonamiento general, sino la generacion incremental de resumenes breves de cadenas de pensamiento (CoT) en chino, pensados para narracion de progreso en tiempo real dentro de asistentes de codigo y de razonamiento. Recibe como entrada el objetivo del usuario, la etapa actual, las actualizaciones recientes y el ultimo fragmento de razonamiento interno, y emite una de tres acciones estrictas: `PHASE` (cabecera de fase mas frase de progreso), `STEP` (frase corta iniciada por `我在`) o `SKIP` (descarte de ruido).

El modelo partiva de una arquitectura tipo Llama (`LlamaForCausalLM`, 24 capas, 16 cabezas de atencion y 2 de clave/valor) con pesos nativos en BF16 (~2,16 GB) y dispone de una cuantizacion dinamica mixta UDQ8 en GGUF (~1,45 GiB) calibrada con un imatrix especifico de 206k tokens. En pruebas con `llama-server` sobre una RTX 4080 Laptop de 12 GB reporta una latencia extremo a extremo p50 de 86,7 ms con reutilizacion de cache de prefijo KV del 100 % y un consumo de VRAM de ~1,8 GB. Es relevante porque ofrece un componente ligero y desplegable en local para convertir el "ruido" de un razonador en actualizaciones legibles, con una tasa de fuga de etiquetas think de 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`), 24 capas, 16 cabezas de atencion (Q) y 2 de clave/valor (KV) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la model card; en el ejemplo de despliegue se usa `-c 8192` |
| Tipos de cuantizacion | BF16 nativo; GGUF UDQ8 (mezcla dinamica BF16 / Q8_0 / Q6_K, 11,50 BPW, con RMSNorm en F32 y exclusion de tipos por debajo de Q6_K y de F16/F32 en lineales) |
| Idiomas soportados | Chino (`zh`) e ingles (`en`); la salida de progreso entrenada es en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF (UDQ8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar compatible con la familia Llama (`LlamaForCausalLM`), con 24 capas y una relacion de 16 cabezas de consulta frente a 2 de clave/valor (agrupacion de atencion GQA). El checkpoint nativo pesa unos 2,16 GB en BF16. La cuantizacion UDQ8 se convierte directamente desde BF16 (`--outtype bf16`, sin intermedio F16) y se calibra con un `imatrix` de 206k tokens compuesto por 300 ejemplos estratificados de CoT con `enable_thinking=False`, equilibrados entre 5 familias de modelos razonadores y las acciones `PHASE`/`STEP`/`SKIP`, mas un 15 % de texto tecnico y codigo general en EN/ZH. Se asignan tensores BF16 a embeddings, salida y capas 0 y 23, F32 a todas las capas RMSNorm y Q8_0/Q6_K a las 154 matrices lineales intermedias.

El entrenamiento fue un SFT completo en BF16 (2 epocas, LR cosenoidal `2.5e-5`, 5 % de warmup, batch efectivo 32) sobre 30.837 ejemplos de paso causal destilados a partir de 5 familias de modelos razonadores de pesos abiertos (DeepSeek, Hy4.1, Qwen4, MiMo, GLM-5.3), que cubren benchmarks y bucles reales de agentes de codigo. Se aplico perdida de entropia cruzada solo sobre las respuestas del asistente y terminacion exacta con `<|im_end|>`. El protocolo de generacion es incremental y de streaming: el modelo procesa fragmentos sucesivos de CoT reutilizando la cache de prefijo KV para mantener baja la latencia.

## Capacidades

- Resumen incremental de cadenas de pensamiento: convierte fragmentos de CoT en actualizaciones concisas de progreso (mediana de 30 caracteres).
- Clasificacion en tres acciones estrictas: `PHASE` (~17 %), `STEP` (~52 %) y `SKIP` (~31 %).
- Filtrado de ruido: descarta repeticiones, vacilaciones y verificaciones aritmeticas triviales devolviendo `[SKIP]`.
- Retencion de anclas concretas: nombres de ficheros, funciones, variables y formulas relevantes.
- Modos de proyeccion derivados: `zh_wozai` (solo frases `我在`) y `zh_outline` (solo cabeceras) sin romper la cache de prefijo KV.
- Formato con cabeceras en negrita y etiquetado especial `转折：` para cambios de direccion.
- Salida en chino para tareas de narracion de progreso; entrada y contexto mixto EN/ZH.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento de multiples pasos: indirecta, como componente del bucle del agente, pero no es un agente por si mismo.
- Capacidades multimodales (vision/audio): no disponible.
- Modo thinking: no aplica como modelo razonador; se usa con `enable_thinking=false` para emparejar el formato de entrenamiento.

## Casos de uso

- Narracion en tiempo real en asistentes de codigo: el proxy `cot-summary-proxy` envia los fragmentos del CoT y recibe resumenes `PHASE`/`STEP` para mostrar al usuario en una TUI; la latencia p50 de ~87 ms encaja con el streaming de la interfaz.
- Ocultacion del razonamiento interno: permite ofrecer transparencia sin exponer el scratchpad completo ni filtrar etiquetas think, con una tasa de fuga medida del 0 %.
- Interfaces de depuracion de agentes: consumir la linea emitida para registrar un trace legible de lo que hace el agente, filtrando con `SKIP` el ruido redundante.
- Supervision de bucles de CI/CD que invocan agentes de codigo: mostrar en el log del pipeline el estado del razonamiento mientras se ejecuta una tarea larga, con ventana configurada en 8192 tokens y reutilizacion de cache.
- Evaluacion/teletraje de trazas de razonadores open-weight: clasificar fragmentos de CoT en etapas mayores (`PHASE`) frente a pasos intermedios (`STEP`) para analitica de uso.
- Demos y entornos de interaccion local: ejecutar en una GPU de portatil (RTX 4080 Laptop, 12 GB) con ~1,8 GB de VRAM, ideal para prototipos en escritorio.
- Generacion de "outline" de una ejecucion: activar el modo `zh_outline` para obtener solo cabeceras de fase y construir un indice navegable de la trayectoria de resolucion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Cumplimiento de formato | 100,0 % (1.443 / 1.443) |
| Fuga de etiquetas think | 0 (0,00 %) |
| Tasa de duplicados respecto a actualizaciones recientes | 0,0 % |
| Longitud mediana del resumen | 30 caracteres |
| Precision global en las 3 acciones | 70,48 % |
| Precisión / Recuperacion / F1 de `PHASE` | 85,03 % / 50,00 % / 62,97 % |
| Precisión / Recuperacion / F1 de `STEP` | 70,41 % / 83,66 % / 76,47 % |
| Precisión / Recuperacion / F1 de `SKIP` | 65,00 % / 58,53 % / 61,60 % |

Mediciones en vivo de `llama-server` (UDQ8, RTX 4080 Laptop 12 GB): latencia extremo a extremo p50 = 86,7 ms (p95 = 105,3 ms; minimo `[SKIP]` = 30,6 ms), prefill de prompt p50 = 10,9 ms con 100 % de reutilizacion de cache de prefijo KV, velocidad de decodificacion ~275 tokens/s y sobrecarga de VRAM ~1,8 GB con `-c 8192 -np 4`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,8 GB con el GGUF UDQ8 y configuracion `-c 8192 -np 4`; el BF16 nativo ronda los 2,16 GB de pesos mas la cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para UDQ8; el autor reporta resultados en una RTX 4080 Laptop de 12 GB. No se reportan pruebas en A100/H100.
- Cabe en GPU de consumo: si, en GPUs de portatil o escritorio con 4 GB o mas en UDQ8, y con 8 GB o mas en BF16 considerando cache KV.
- Opciones de despliegue: `llama.cpp` / `llama-server` (documentado en la model card, con `-ngl 99 -c 8192 -np 4 --jinja --cache-reuse 256`). Otras herramientas no se mencionan en la informacion disponible.
- Latencia y throughput: p50 = 86,7 ms extremo a extremo y ~275 tokens/s en decodificacion sobre RTX 4080 Laptop 12 GB (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-CoT-Summary | 1,08B | No disponible (config de uso 8192) | Cumplimiento de formato 100 %, precision de 3 acciones 70,48 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| openbmb/MiniCPM5-1B-SFT | ~1B | No disponible | Modelo base generalista; sin metricas de tarea resumen disponibles en la informacion | Apache-2.0 | Hugging Face |
| Modelos razonadores originales (DeepSeek, Qwen, GLM, MiMo, Hy4.1) | Mayores (no especificado) | Variable (no especificado) | No orientados a resumir su propio CoT; el modelo destilado consume sus trazas | Variable | Disponibles publicamente |

## Limitaciones y advertencias

- El modelo es una pieza especializada: no es un asistente de chat generalista ni pretende responder preguntas del usuario; emite acciones `PHASE`/`STEP`/`SKIP` orientadas al protocolo de narracion.
- La precision global de las tres acciones es 70,48 %; en particular `PHASE` tiene una recuperacion del 50,00 % y `SKIP` precision del 65,00 %, por lo que pueden aparecer clasificaciones suboptimas.
- La salida entrenada es en chino; el uso en castellano u otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion: la model card incluye una regla explicita de no inventar conclusiones, lo que sugiere que sin salvaguardas podria adelantar contenido no presente en el fragmento.
- Restricciones de licencia: Apache-2.0, sin clausulas restrictivas conocidas para uso comercial; los datos de entrenamiento son privados y no se redistribuyen.
- Dependencia de la configuracion `enable_thinking=false` y del formato de prompt (`chat_template_kwargs`) para igualar el entrenamiento; usarlo con otro plantilla puede degradar el formato.
- No se reportan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K); solo metricas especificas de la tarea de resumen.
- Repositorio sin descargas ni likes al momento de la ficha; la madurez del soporte de la comunidad no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Proxy de streaming y TUI asociado: https://github.com/shuiyue-cmyk/cot-summary-proxy
- Otros enlaces (papers, blogs, demos): no disponible en la informacion proporcionada.
