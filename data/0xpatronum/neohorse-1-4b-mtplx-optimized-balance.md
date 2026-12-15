# 0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Balance

## Resumen

NeoHorse-1-4B-MTPLX-Optimized-Balance es un paquete de pesos cuantizados en 6 bits del modelo TokenRhythm/NeoHorse-1-4B, preparado por el usuario 0xPatronum para su uso con MTPLX sobre Apple Silicon. No es un modelo entrenado desde cero: es una redistribución optimizada que cuantiza el modelo base con la herramienta MTPLX Forge siguiendo el estilo de los niveles oficiales Optimized Speed, Balance y Quality, siendo esta la variante Balance, recomendada como opción por defecto por su equilibrio entre calidad y velocidad.

El valor técnico principal del paquete es que restaura la cabeza de predicción multi-token (MTP) y la torre de visión del modelo Qwen/Qwen3.5-4B, que el lanzamiento original de NeoHorse no incluía. Con esa cabeza injertada, MTPLX puede generar borradores de tokens de forma nativa mediante decodificación especulativa, lo que acelera la inferencia sin alterar la salida final, ya que cada token propuesto se verifica contra el modelo principal. El autor reporta unos 121 tokens por segundo en decodificación sobre Apple Silicon con prompts cortos.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y una huella en disco de 4,0 GB (4,3 GB de tamaño total del repositorio). Su relevancia actual radica en que ofrece una vía práctica para ejecutar un modelo conversacional de 4B parámetros con aceleración especulativa en hardware de Apple, un nicho con pocas alternativas pulidas y listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); incluye cabeza MTP restaurada de Qwen3.5-4B |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín (6-bit affine) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es TokenRhythm/NeoHorse-1-4B, un transformer de la familia Qwen3.5 con unos 4.000 millones de parámetros. Este paquete no aporta entrenamiento nuevo: aplica cuantización de 6 bits con MTPLX Forge y reinyecta la cabeza de predicción multi-token y la torre de visión procedentes de Qwen/Qwen3.5-4B. La cabeza MTP permite que MTPLX genere tokens candidatos en paralelo que luego son verificados por el modelo principal, de modo que la decodificación especulativa es sin pérdida y la salida es idéntica a la decodificación convencional.

La innovación destacable es precisamente ese injerto de la cabeza MTP: como fue entrenada sobre el modelo base y no sobre NeoHorse, la tasa de aceptación de los borradores puede ser algo menor que con una cabeza emparejada, según advierte el autor. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo texto, con pipeline `text-generation`.
- Decodificación especulativa nativa mediante la cabeza MTP restaurada, con verificación por el modelo principal (salida sin pérdida).
- Capacidad de visión potencial: el paquete incluye la torre de visión de Qwen3.5-4B, aunque no se documenta su funcionamiento en este formato.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender chats multi-turno ejecutándose íntegramente en Apple Silicon gracias a MLX y MTPLX, sin depender de la nube, con una velocidad reportada de unos 121 tok/s en decodificación.
- Prototipado de aplicaciones de IA en portátiles Apple: desarrolladores que necesitan un modelo de 4B con licencia permisiva para iterar rápido en local, aprovechando la cuantización de 6 bits (4,0 GB en disco) para reducir el consumo de memoria unificada.
- Evaluación de decodificación especulativa: investigadores que quieran medir tasas de aceptación y ganancias de throughput con MTPLX usando una cabeza MTP restaurada, comparando el comportamiento con cabezas emparejadas.
- Generación de texto de baja latencia en entornos sin GPU dedicada: al estar optimizado para el stack MLX/MTPLX, encaja en flujos donde no hay acceso a CUDA y se busca una alternativa sobre Metal.
- Base para ajuste fino o destilación: al ser Apache-2.0 y estar en safetensors, puede servir como punto de partida para experimentos de adaptación (LoRA, por ejemplo) en un modelo de 4B manejable en memoria.
- Servicio local de texto mediante `mtplx serve`: el README documenta un comando de servicio directo, útil para exponer el modelo como endpoint HTTP en una máquina Apple para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es la velocidad de decodificación medida: aproximadamente 121 tokens por segundo sobre Apple Silicon con MTPLX 3.0.0 y un prompt corto, usando MTP.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 4,0 GB de pesos en disco en cuantización de 6 bits; el consumo en ejecución será algo superior por el contexto y los buffers de inferencia (cifra exacta no disponible).
- GPU recomendadas: hardware Apple Silicon (M-series); el paquete está específicamente optimizado para MLX y MTPLX. No se documenta soporte para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica para tarjetas NVIDIA con el stack documentado.
- Opciones de despliegue: MTPLX (`mtplx serve --model ./NeoHorse-1-4B-MTPLX-Optimized-Balance`), descarga con `hf download`; otras herramientas (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este formato.
- Latencia y throughput estimados: unos 121 tok/s de decodificación con MTP en Apple Silicon, prompt corto, MTPLX 3.0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTPLX-Optimized-Balance | 4B (no verificado) | no disponible | ~121 tok/s (Apple Silicon, MTP) | Apache-2.0 | Hugging Face, formato MLX 6-bit |
| TokenRhythm/NeoHorse-1-4B (base) | 4B (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face; sin cabeza MTP ni torre de visión |
| Qwen/Qwen3.5-4B | 4B (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face; origen de la cabeza MTP y la torre de visión injertadas |

## Limitaciones y advertencias

- La cabeza MTP fue entrenada sobre el modelo base, no sobre NeoHorse, por lo que la tasa de aceptación de borradores puede ser inferior a la de una cabeza emparejada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- No se declaran idiomas soportados ni longitud de contexto; conviene validar ambos antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los riesgos habituales de un modelo de 4B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el paquete hereda las condiciones de NeoHorse-1-4B y Qwen3.5-4B; el autor atribuye todo el crédito a TokenRhythm y al equipo de Qwen.
- El paquete está orientado exclusivamente a Apple Silicon con MLX/MTPLX; no hay evidencia de funcionamiento en otros stacks.
- La cuantización de 6 bits introduce una pérdida de precisión respecto a los pesos originales, aunque el autor la presenta como la variante recomendada por defecto.
- El número de descargas (45) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Balance
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Qwen3.5-4B (origen de la cabeza MTP y la torre de visión): https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
