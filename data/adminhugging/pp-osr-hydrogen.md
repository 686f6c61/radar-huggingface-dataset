# AdminHugging/PP-OSR-Hydrogen

## Resumen

PP-OSR-Hydrogen (PP-OSR-H) es un modelo vision-language de muy pequeno tamano desarrollado por el proyecto PacPerlar (PPAI) bajo el identificador AdminHugging. Se trata de la primera incursion del proyecto en el terreno multimodal: recibe una imagen de 128x128 pixeles y genera una unica frase en ingles que la describe (image captioning). Con 49.996.390 parametros reales, esta construido integramente con una arquitectura propia denominada `ppai`, entrenada desde cero sin partir de pesos preentrenados de terceros.

El modelo combina un encoder ViT de 7,26 millones de parametros (parches de 8x8, dimension 384, cuatro capas) con un proyector lineal de 384 a 512 y un decoder de texto de 42,74 millones de parametros (dimension 512, diez capas, FFN de 1792). El contexto maximo es de 1024 tokens y el vocabulario BPE de 16.384 entradas fue entrenado desde cero sobre texto en ruso, ingles y codigo Python.

Su relevancia es fundamentalmente didactica y de investigacion: documenta con transparencia el proceso de entrenamiento (12.250 pasos, dos epocas sobre 15.000 imagenes de los splits val y test de COCO-Caption) y sus propios fallos. El autor reconoce explicitamente que el modelo ha aprendido mejor el patron linguistico de las leyendas de COCO que la vinculacion visual real, por lo que la calidad de las descripciones es limitada y frecuentemente plantilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ppai` (ViT encoder + proyector + decoder transformer causal), codigo propio fuera de transformers |
| Parametros totales | 49.996.390 (encoder ViT 7,26 M + proyector 0,20 M + decoder 42,74 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (unico idioma de las leyendas de COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, ~191 MB); tokenizer.json; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La imagen de entrada (128x128, RGB normalizada a [-1, 1]) se divide en 256 parches de 8x8 pixeles. A esa secuencia se anade un token CLS, de modo que el ViT procesa 257 vectores de dimension 384 a traves de cuatro capas. La salida se proyecta de 384 a 512 dimensiones y se inyecta como prefijo antes de la secuencia de texto en el decoder causal. La funcion de perdida se calcula exclusivamente sobre los tokens de la leyenda: las posiciones correspondientes a la imagen se enmascaran con `-100`. El decoder tiene diez capas, dimension 512 y FFN de 1792, y genera la leyenda de forma autorregresiva.

El entrenamiento se realizo desde cero sobre 15.000 imagenes de los splits de validacion y test de COCO-Caption, con un total de 75.048 leyendas, durante dos epocas (12.250 pasos), batch de 24, learning rate 6e-4 con scheduler coseno y 200 pasos de warmup, en bf16 sobre una unica RTX 3050 de 6 GB durante aproximadamente 2,8 horas. La perdida descendio de 9,73 a 1,65 y seguia bajando en el ultimo paso, lo que indica que el modelo no ha convergido. No se aplico RLHF, DPO ni ninguna fase de alineacion; tampoco hay preentrenamiento a gran escala: es un modelo entrenado unicamente con la senal de supervision de esas 75.048 leyendas.

## Capacidades

- Generacion de leyendas de imagen en ingles (image captioning) a partir de entradas de 128x128.
- Produccion de frases gramaticalmente correctas y con estructura tipica de leyenda COCO.
- Reconocimiento aproximado de la tematica general de la escena (interiores, personas, animales, objetos cotidianos).
- Generacion de texto autorregresiva con decodificacion greedy (el ejemplo de la model card usa `argmax`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Capacidades especiales (modo thinking, vision de alta resolucion, audio): no disponibles; la vision se limita a 128x128.

## Casos de uso

- Prototipado educativo de arquitecturas vision-language: sirve para estudiar de punta a punta como se conecta un ViT con un decoder causal, con codigo de arquitectura incluido en el repositorio y un coste de computo minimo (menos de 3 horas en una GPU de 6 GB).
- Generacion de leyendas aproximadas en pipelines de etiquetado masivo de baja exigencia: para prellenar metadatos de imagenes donde solo se necesita una descripcion tematica general y se acepta revision humana posterior.
- Baseline de referencia en experimentos de captioning: util como punto de partida minimo (50 M de parametros) contra el que medir mejoras al anadir datos, resolucion o pasos de entrenamiento.
- Docencia y divulgacion sobre limites del aprendizaje supervisado: sus fallos documentados (confusion de objetos, leyendas plantilla) ilustran de forma concreta la diferencia entre aprender un patron linguistico y aprender grounding visual.
- Pruebas de integracion de arquitecturas custom en transformers: permite validar flujos de `trust_remote_code`, carga de safetensors y despliegue de codigo de modelado propio en entornos controlados.
- Experimentos de investigacion sobre data efficiency: al estar entrenado con solo 75.048 leyendas y desde cero, es un sujeto de estudio para medir cuanto rinde un modelo sin preentrenamiento a gran escala.
- Generacion de descripciones en herramientas internas de accesibilidad de baja criticidad: solo si se acepta que la salida es aproximada y requiere validacion, nunca como unico mecanismo de descripcion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 150 imagenes de COCO con 5 leyendas de referencia por imagen (imagenes a 128x128; los competidores las reciben reescaladas a 224):

| Modelo | Parametros | BLEU-4 | CIDEr | ROUGE-L | Segundos / 150 imagenes |
|---|---:|---:|---:|---:|---:|
| PP-OSR-H (propio) | 50 M | 6,15 | 12,12 | 25,44 | 354 |
| ViT-GPT2 (nlpconnect) | ~180 M | 24,94 | 76,83 | 43,36 | 46 |
| BLIP-base (Salesforce) | ~990 M | 25,44 | 74,07 | 44,21 | 45 |
| GIT-base (microsoft) | ~177 M | 10,37 | 40,77 | 30,98 | 15 |

El propio autor atribuye la diferencia a los datos de preentrenamiento (cientos de millones de pares imagen-texto en ViT-GPT2 y BLIP, decenas de millones en GIT, frente a 75.048 leyendas en PP-OSR-H) y no a la arquitectura. En velocidad, el modelo es entre 6 y 8 veces mas lento que BLIP (2,4 s por imagen frente a 0,3 s) porque genera sin KV-cache, recalculando la secuencia completa en cada token.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de ~191 MB mas activaciones y contexto); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno en una RTX 3050 de 6 GB. Una RTX 4090, A100 o H100 no aportan ventaja practica por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: unicamente transformers con `trust_remote_code=True` (el codigo de arquitectura `ppai` viaja en el repositorio). No hay soporte de llama.cpp, Ollama ni GGUF, y no consta soporte de vLLM ni TGI.
- Latencia y throughput estimados: ~2,4 segundos por imagen segun la medicion del autor (generacion sin KV-cache, token a token con recalculo completo); ~0,42 imagenes por segundo en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (COCO, 150 img) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PP-OSR-H | 50 M | 1024 | 6,15 | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| ViT-GPT2 (nlpconnect) | ~180 M | 1024 (GPT-2) | 24,94 | MIT (GPT-2 + ViT) | Hugging Face, transformers estandar |
| BLIP-base (Salesforce) | ~990 M | 512 (BERT-base) | 25,44 | BSD-3-Clause | Hugging Face, transformers estandar |
| GIT-base (microsoft) | ~177 M | 1024 | 10,37 | MIT | Hugging Face, transformers estandar |

PP-OSR-H es el unico de los cuatro entrenado desde cero sin preentrenamiento multimodal, el de menor numero de parametros y el unico que exige cargar codigo remoto. Su ventaja es el coste de entrenamiento (2,8 horas en una GPU de 6 GB) y la transparencia del proceso; su desventaja es un rendimiento muy inferior en todas las metricas de captioning y una velocidad de inferencia 6-8 veces peor.

## Limitaciones y advertencias

- Grounding visual debil: el modelo ha aprendido el patron linguistico de las leyendas de COCO mas que la relacion con la imagen; confunde objetos con frecuencia (por ejemplo, describe un avion y una noria ante la foto de una bicicleta con un reloj como rueda).
- Alucinacion frecuente: genera descripciones plausibles pero incorrectas, sustituyendo el contenido real por plantillas tipicas.
- Datos de entrenamiento limitados: solo 15.000 imagenes de los splits val y test de COCO; no se uso el split de entrenamiento, lo que agrava el sobreajuste a plantillas.
- Resolucion muy baja (128x128): texto, caras, matriculas y detalles finos son indistinguibles.
- Solo ingles: no soporta castellano ni ningun otro idioma.
- Modelo no convergido: la perdida seguia descendiendo en el ultimo paso tras dos epocas (12.250 pasos).
- Sin alineacion: no hay RLHF ni DPO, por lo que no existen garantias de utilidad, veracidad ni seguridad en las salidas.
- Rendimiento muy por debajo de alternativas preentrenadas en BLEU-4, CIDEr y ROUGE-L, y latencia 6-8 veces superior por ausencia de KV-cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad real del modelo hace desaconsejable cualquier uso en produccion sin validacion humana.
- Dependencia de codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_ppai.py` y `modeling_ppai_vl.py` antes de desplegarlo.
- Sin soporte de llama.cpp, GGUF, Ollama, vLLM ni TGI: el despliegue queda limitado a transformers.
- Sesgos: hereda los sesgos de las leyendas de COCO (escenas cotidianas occidentales, vocabulario acotado) y no se ha evaluado su comportamiento fuera de esa distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdminHugging/PP-OSR-Hydrogen
- Repositorio de codigo de arquitectura: incluido en el propio repositorio de Hugging Face (`modeling_ppai.py`, `modeling_ppai_vl.py`, `configuration_ppai.py`)
- Script de evaluacion citado por el autor: `ench/caption_bench.py` (referenciado en la model card; no se proporciona URL publica)
- Paper, blog o demo adicionales: no disponible
