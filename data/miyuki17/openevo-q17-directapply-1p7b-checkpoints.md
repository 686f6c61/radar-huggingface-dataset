# miyuki17/openevo-q17-directapply-1p7b-checkpoints

## Resumen

OpenEvo Q17 DirectApply 1.7B Checkpoints es un repositorio de publicacion de puntos de control (checkpoints) de LoRA derivados de Qwen/Qwen3-1.7B, desarrollado por el usuario miyuki17. No se trata de un modelo entrenado para uso general, sino de una superficie de publicacion de estados intermedios de un experimento de investigacion sobre agentes: la trayectoria "sealed Q17 DirectApply / No-GDR WebShop Stage2", correspondiente al experimento `202609082022-q17-directapply-no-gdr`.

El objetivo declarado es permitir re-evaluacion longitudinal, analisis de curvas de aprendizaje, estudios de dinamica de checkpoints, estudios de mecanismo y reproducibilidad. El autor insiste en que la publicacion de una ronda no implica que haya sido seleccionada como el mejor checkpoint: se publica cobertura longitudinal completa, no seleccion basada en resultados.

El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con licencia Apache 2.0. Los adaptadores se distribuyen en formato PEFT/LoRA sobre safetensors. El repositorio ocupa 327,1 GB, un tamano desproporcionado respecto al modelo base, coherente con la acumulacion de multiples rondas de checkpoint. A fecha de la consulta no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) con adaptadores LoRA/PEFT |
| Parametros totales | 1.700 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) |
| Tamano del repositorio | 327,1 GB |
| Experimentos incluidos | `202609082022-q17-directapply-no-gdr` (tratamiento DirectApply / No-GDR veto authority) |
| Cobertura publicada | Rondas 0-2 (rondas 0-1 con payload exacto; ronda 2 como puntero de estado sin cambios) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo entrenado desde cero, sino adaptadores LoRA (PEFT) aplicados sobre Qwen3-1.7B. La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de la familia Qwen3; los detalles de atencion, tokenizador y contexto deben consultarse en la model card del modelo base, ya que no se reproducen aqui.

El entrenamiento corresponde a un experimento de agente sobre el entorno WebShop (comercio electronico simulado) en su "Stage2", con una condicion experimental denominada DirectApply / No-GDR (sin mecanismo de veto GDR). El autor no publica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion metodologica destacable no es arquitectonica sino de publicacion: se distribuye la trayectoria completa de checkpoints por rondas, con manifiestos exactos y hashes, para permitir analisis de dinamica de aprendizaje sin sesgo de seleccion por resultados. Los archivos crudos de rollouts, registros de replay y contenido de evaluacion protegido no se publican.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-1.7B (capacidades del modelo base, no verificadas de forma independiente en este repositorio).
- Comportamiento de agente en entornos de comercio electronico simulado (WebShop), adquirido mediante el ajuste fino del experimento Q17.
- Ejecucion de politicas de accion tipo DirectApply, segun la condicion experimental descrita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador.
- Razonamiento multi-paso: orientado al bucle de decision de agente en WebShop, no documentado fuera de ese entorno.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de curvas de aprendizaje: comparar el rendimiento de las rondas 0, 1 y 2 sobre el mismo conjunto de evaluacion para trazar la evolucion del ajuste y detectar mesetas o degradaciones.
- Estudios de dinamica de checkpoints: medir la distancia en el espacio de pesos entre rondas sucesivas y correlacionarla con cambios de comportamiento en WebShop.
- Reproducibilidad de experimentos de agentes: reconstruir la trayectoria exacta del experimento `202609082022-q17-directapply-no-gdr` a partir de los manifiestos y hashes publicados.
- Investigacion sobre mecanismos de veto: comparar la condicion DirectApply / No-GDR con variantes con GDR para aislar el efecto del mecanismo de veto en las decisiones del agente.
- Re-evaluacion longitudinal: someter checkpoints antiguos a nuevos conjuntos de evaluacion para detectar si el rendimiento reportado era estable o dependiente del protocolo original.
- Docencia y formacion en IA: usar la trayectoria publicada como ejemplo real de publicacion de checkpoints intermedios con trazabilidad criptografica.
- Auditoria de publicacion selectiva: verificar que la cobertura por rondas no oculta resultados desfavorables, gracias a los manifiestos e indices machine-readable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-1.7B requiere aproximadamente 3,4 GB de VRAM en FP16 y alrededor de 1-2 GB en cuantizaciones de 4 bits; los adaptadores LoRA anaden una sobrecarga pequena, aunque no se especifica su tamano exacto.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para el modelo base en FP16; A100 o H100 solo necesarias para entrenamiento o evaluacion por lotes a gran escala.
- Cabe en GPU consumer: si, el modelo base en FP16 o 4 bits cabe en GPUs de gama media.
- Opciones de despliegue: al ser adaptadores PEFT, se cargan con la libreria `peft` junto al modelo base; para servicio se puede usar vLLM o TGI tras fusionar los adaptadores, o llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 327,1 GB, por lo que conviene descargar solo las rondas necesarias mediante los manifiestos de `checkpoints/round-XXX/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenEvo Q17 DirectApply 1.7B Checkpoints | 1.700 M (base) + LoRA | No disponible | Adaptadores de investigacion sobre Qwen3-1.7B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1.700 M | No disponible en esta ficha | Modelo base denso | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Adaptadores LoRA de investigacion comparables | Variable | Variable | PEFT sobre modelos abiertos | Variable | No disponible |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es una superficie de publicacion de checkpoints de investigacion, con cero descargas y sin evaluacion independiente.
- El ajuste esta especializado en WebShop Stage2; el comportamiento fuera de ese entorno no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: no evaluado para este adaptador; hereda los riesgos del modelo base Qwen3-1.7B, que no se detallan aqui.
- Sesgos conocidos: no documentados; dependen del dataset de entrenamiento del experimento, no publicado.
- Cobertura incompleta: la publicacion esta en curso y solo cubren las rondas 0-2; las rondas restantes pueden aparecer o no, lo que limita la reproducibilidad completa a fecha de hoy.
- Contenido deliberadamente omitido: rollouts crudos, registros de replay, contenido de evaluacion protegido y logs de proveedor no son publicos, lo que impide una auditoria completa del proceso de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de calidad hace desaconsejable su uso en produccion sin validacion propia.
- El gran tamano del repositorio (327,1 GB) puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miyuki17/openevo-q17-directapply-1p7b-checkpoints
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice de cobertura: `checkpoint-index.json` dentro del repositorio
- Manifiestos por ronda: `checkpoints/round-XXX/` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
