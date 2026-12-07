# goombalab/ark-2b-1elu-8k

## Resumen

Ark 2B 1+ELU 8K es un checkpoint de 2.275 millones de parametros (2.274.836.592 exactamente) publicado por el laboratorio goombalab, asociado al articulo "Not Every Token Deserves Softmax" (arXiv:2612.06276). El modelo se presenta como un modelo de generacion de texto de tipo causal entrenado con secuencias de 8.192 tokens, lo que situa su ventana de contexto en el rango de los 8K.

La arquitectura se desvia del transformer clasico: la model card indica 28 capas, 20 cabezas de consulta (query heads) y 4 grupos de clave-valor (KV groups), donde cada grupo KV mantiene un estado recurrente por capa. Esta combinacion de atencion con estados recurrentes sugiere un diseno hibrido entre atencion y mecanismos recurrentes, coherente con el titulo del paper que cuestiona el uso indiscriminado de softmax sobre todos los tokens. El modelo se distribuye en safetensors en FP32 y requiere una version habilitada para Ark de la libreria rAttentionFLA.

Su relevancia es fundamentalmente de investigacion: es un checkpoint pequeno (2B) pensado para reproducir y evaluar la propuesta del paper, no un modelo de produccion con documentacion extensa. La model card es minima y no aporta informacion sobre datos de entrenamiento, licencia, idiomas ni benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion y estados recurrentes por grupo KV (Ark, segun rAttentionFLA) |
| Parametros totales | 2.274.836.592 (2.275B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (entrenado con secuencias de 8K) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; la carga verificada es en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) |
| Capas | 28 |
| Cabezas de consulta | 20 |
| Grupos KV | 4 (con un estado recurrente por capa y grupo) |
| Libreria requerida | rAttentionFLA con soporte Ark, mas `fla` para registrar Ark en Transformers |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer causal con 28 capas, 20 cabezas de consulta y 4 grupos KV. La particularidad es que cada grupo KV mantiene un estado recurrente por capa, lo que lo aleja del transformer de atencion completa estandar y lo acerca a esquemas hibridos entre atencion y recurrencia. El articulo de referencia, "Not Every Token Deserves Softmax", sugiere que la innovacion central consiste en no aplicar softmax de forma uniforme a todos los tokens, sino en combinar atencion con mecanismos recurrentes que reduzcan el coste asociado a la ventana completa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card unicamente confirma que el entrenamiento uso secuencias de 8.192 tokens y que la carga directa y la decodificacion con cache fueron verificadas en BF16 sobre una H100 con la revision `36463074193`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal explicita mas alla del esquema recurrente descrito.

## Capacidades

- Generacion de texto causal: el pipeline declarado es `text-generation`, por lo que el uso previsto es la continuacion y generacion autoregresiva de texto.
- Contexto de 8.192 tokens: adecuado para documentos de longitud media y conversaciones multi-turno moderadas.
- Decodificacion con cache: la model card confirma que la decodificacion con cache fue verificada en BF16, lo que permite inferencia incremental.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Razonamiento, codigo y matematicas: no se documentan evaluaciones ni capacidades especificas.

## Casos de uso

- Investigacion sobre arquitecturas alternativas a softmax: el modelo permite reproducir y extender los experimentos del paper "Not Every Token Deserves Softmax" en un checkpoint de 2B manejable en una sola GPU.
- Experimentos de atencion hibrida y estados recurrentes: util para comparar el comportamiento de los estados recurrentes por grupo KV frente a la atencion completa en tareas controladas.
- Generacion de texto de dominio general en prototipos: con 8K de contexto puede emplearse para completar documentos, resumir pasajes o generar borradores en entornos de laboratorio.
- Evaluacion comparativa de eficiencia: al ser un modelo pequeno con estado recurrente, sirve para medir latencia y memoria frente a transformers de tamano similar.
- Fine-tuning academico: su tamano de 2.275B y su formato safetensors lo hacen apto para ajuste fino en una unica GPU de gama alta dentro de proyectos de investigacion.
- Reproducibilidad de resultados: la revision concreta y la verificacion en H100 permiten replicar la carga y la decodificacion en entornos con la misma configuracion.
- Base para estudios de cuantizacion: al publicarse en FP32, es un punto de partida para analizar el impacto de cuantizar a BF16, FP16 o formatos de menor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 9,1 GB solo para pesos (2.275B x 4 bytes), mas overhead de activaciones y cache; el repositorio ocupa 9,1 GB.
- VRAM estimada en BF16: en torno a 4,5 GB para pesos, mas activaciones y estados recurrentes.
- GPU recomendadas: la model card verifica la carga y decodificacion en una H100; por tamano, una A100 de 40/80 GB o una RTX 4090 de 24 GB deberian ser suficientes en BF16.
- Cabe en GPU de consumo: si, en BF16 previsiblemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantizacion, aunque no se documentan formatos cuantizados oficiales.
- Opciones de despliegue: requiere `fla` para registrar Ark en Transformers y una version habilitada para Ark de rAttentionFLA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se confirma que la decodificacion con cache funciona en BF16 sobre H100.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos y calidad.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin garantias legales hasta confirmacion del autor.
- Idiomas no declarados: se desconoce el soporte multilingue real y el rendimiento fuera del idioma o idiomas de entrenamiento.
- Riesgo de alucinacion: al no haber datos de evaluacion ni de alineacion, no puede descartarse un comportamiento generativo con alucinaciones.
- Dependencia de software especifico: requiere `fla` y una version de rAttentionFLA con soporte Ark; no funciona con un stack estandar de Transformers sin esas dependencias.
- Contexto limitado a 8K: insuficiente para documentos largos o conversaciones muy extensas.
- Pesos en FP32: el repositorio de 9,1 GB es mas pesado que una distribucion en BF16, lo que incrementa los requisitos de almacenamiento y transferencia.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en pipelines de agentes sin validacion previa.
- Madurez: creado y actualizado el mismo dia (2026-12-07) con cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goombalab/ark-2b-1elu-8k
- Paper: https://arxiv.org/abs/2612.06276
- Repositorio rAttentionFLA: https://github.com/AvivBick/rAttentionFLA
