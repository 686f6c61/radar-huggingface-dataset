# Aleph-Alpha/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini es el miembro más pequeno de la familia Bienenelfe de modelos de mezcla de expertos (MoE) de Aleph Alpha, disenados para aleman e ingles. Cuenta con 11.900 millones de parametros totales y solo 645 millones activos por token, lo que lo convierte en un MoE de escala reducida pero con la misma arquitectura que Bienenelfe 1. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.048.576, y se distribuye bajo licencia Apache 2.0 en FP8 y BF16.

El modelo esta pensado explicitamente para investigacion academica y experimentacion: permite entrenar, ajustar y sondear un MoE disperso con presupuestos de computo asequibles, algo poco habitual en modelos abiertos de esta categoria. Aleph Alpha advierte que no es un modelo frontera ni un sustituto de Bienenelfe 1.1, y que no debe integrarse en sistemas de IA ni usarse en produccion.

Su relevancia actual radica en que ofrece una arquitectura MoE realista (50 capas MoE, 384 expertos enrutados, 6 seleccionados por token, 1 experto compartido) con atencion deslizante 4:1, modo de razonamiento y tool calling, todo bajo licencia permisiva y con pesos disponibles en formatos adecuados para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (50 capas MoE, 384 expertos enrutados, 6 por token, 1 compartido) |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 645.767.424 (0,65B) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 (recomendado <=262.144 en tareas complejas) |
| Tipos de cuantizacion | FP8 (principal), BF16 (ramas de checkpoints) |
| Idiomas soportados | Aleman, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16); GGUF disponible en repo separado |
| Libreria de inferencia | vLLM (con plugin aleph-alpha-inference) |
| Fecha de publicacion | 12 de diciembre de 2026 |
| Corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Modo de razonamiento | Si |
| Tool calling | Si |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 50 capas de mezcla de expertos, 384 expertos enrutados con 6 seleccionados por token y 1 experto compartido. Emplea atencion deslizante en proporcion 4:1 respecto a atencion completa, y fue entrenado con el optimizador Muon. La arquitectura replica la de Bienenelfe 1 a una anchura reducida en un factor de aproximadamente 2,5, con tasa de aprendizaje y tamano de lote ajustados.

El preentrenamiento parte de cero con 10T tokens, seguido de 2T tokens de mid-training y 100B tokens de contexto largo. El postentrenamiento incluye SFT con datos bilingues filtrados (mezcla de datasets abiertos y datos sinteticos) y RL con entornos que cubren razonamiento, uso agente e instrucciones. El computo total de entrenamiento asciende a 5,05x10^22 FLOPs, y a 1,85x10^23 FLOPs si se incluye la generacion de datos sinteticos. El checkpoint principal corresponde al paso 2.000 de RL en FP8, con ramas intermedias en BF16 cada 500 pasos y una variante con destilacion on-policy desde Bienenelfe 1.1.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Modo de razonamiento (etiquetas think) activable mediante parser dedicado en vLLM.
- Tool calling y function calling.
- Razonamiento multi-paso y flujos agente.
- Generacion de codigo y asistencia en tareas de programacion.
- Recuperacion aumentada (RAG) con contexto de hasta 262.144 tokens.
- Capacidad multilingue limitada a aleman e ingles.
- Contexto largo extensible hasta 1.048.576 tokens (no recomendado para tareas complejas por encima de 262.144).
- Pesos disponibles en FP8 y BF16, con variantes GGUF para despliegue local.

## Casos de uso

- Investigacion academica sobre MoE: el modelo permite entrenar, hacer fine-tuning y sondear una arquitectura MoE dispersa real con presupuestos de computo reducidos, gracias a sus 0,65B parametros activos y a los checkpoints intermedios publicados.
- Experimentos de razonamiento multi-paso: con modo de razonamiento y RL entrenado en entornos de razonamiento, sirve como proxy para estudiar tecnicas de cadena de pensamiento y destilacion.
- Investigacion en tool calling y agentes: los entornos de RL cubren uso agente e instrucciones, lo que lo hace util para probar pipelines de function calling antes de escalar a modelos mayores.
- Evaluacion de tecnicas de contexto largo: la ventana nativa de 262.144 tokens y la extension hasta 1.048.576 permiten estudiar degradacion y estrategias de atencion en contextos extensos.
- Fine-tuning bilingue aleman-ingles: su licencia Apache 2.0 y su enfoque bilingue lo hacen adecuado para estudiar adaptacion a dominios especificos en estos dos idiomas.
- Comparacion de recetas de postentrenamiento: las ramas RL y RL con destilacion on-policy permiten comparar metodologias de RL y destilacion a escala reducida.
- Prototipado de sistemas RAG en investigacion: la combinacion de contexto largo y tool calling facilita experimentos de recuperacion y generacion en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- FP8: los pesos requieren aproximadamente 12,2 GB y una GPU con soporte nativo de FP8 (por ejemplo, H100 o B200).
- BF16: los pesos requieren aproximadamente 23,8 GB y una GPU A100.
- En GPUs sin soporte FP8, como la A100, debe usarse la revision `rl-step2000-bf16`.
- El repositorio completo ocupa 215,3 GB, aunque la inferencia solo necesita cargar un checkpoint.
- Despliegue mediante vLLM con el paquete `aleph-alpha-inference>=3` o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`.
- Existe una version GGUF en un repositorio separado para despliegue con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini | 11,9B / 0,65B | 262.144 (hasta 1.048.576) | Apache 2.0 | Hugging Face, FP8/BF16/GGUF |
| Bienenelfe 1 | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Bienenelfe 1.1 | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada. La comparativa se limita a la relacion jerarquica dentro de la propia familia Bienenelfe: Bienenelfe-Mini es la variante reducida de Bienenelfe 1, con la misma arquitectura y receta de entrenamiento a menor anchura.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no esta destinado a integracion en sistemas de IA, uso en produccion ni ningun otro tipo de despliegue.
- No es un modelo frontera ni un sustituto de Bienenelfe 1.1; sus capacidades son las de un MoE pequeno bien entrenado.
- Solo soporta aleman e ingles; no hay capacidades multilingues fuera de estos idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no disponible.
- Aunque la licencia es Apache 2.0, las restricciones de uso responsable se documentan en un archivo separado (RESPONSIBLE_USE.md).
- El contexto recomendado para tareas complejas es de hasta 262.144 tokens; el uso por encima de ese limite puede degradar el rendimiento.
- Requiere un plugin especifico de vLLM (aleph-alpha-inference) para servirse correctamente, lo que anade dependencias de despliegue.
- El checkpoint principal esta en FP8, por lo que GPUs sin soporte nativo necesitan una revision BF16 alternativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Bienenelfe-Mini Base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Bienenelfe-Mini SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Bienenelfe-Mini GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Bienenelfe 1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/blob/main/RESPONSIBLE_USE.md
- Blog post: https://aleph-alpha.com/en/blog/bienenelfe-mini/
- Tech report: https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf
- Repositorio aleph-alpha-inference: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Codigo de practicas EU GPAI: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Paper 1: https://arxiv.org/abs/2512.11614
- Paper 2: https://arxiv.org/abs/2601.17858
