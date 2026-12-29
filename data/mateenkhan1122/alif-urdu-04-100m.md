# Mateenkhan1122/alif-urdu-04-100m

## Resumen

Alif Urdu 04 100M (denominado MSSE-100M-Urdu-4 en la model card) es un modelo de generacion de texto en urdu de tipo Mixture-of-Experts (MoE) disperso, entrenado desde cero por Abdul Mateen dentro de la familia MSSE (Multi-scale Sparse Expert). Cuenta con 98.550.272 parametros totales y aproximadamente 61 millones de parametros activos por token, con un vocabulario de 48.000 entradas y una longitud de contexto configurada de 8192 tokens (aunque el entrenamiento solo se realizo con secuencias de 2048 tokens).

Se trata de un modelo base (pretrained), sin etapas de instruction tuning ni alineacion de seguridad, orientado a investigacion sobre modelos MoE pequenos, educacion y experimentacion, o como punto de partida para fine-tuning. Su relevancia radica en ser uno de los pocos modelos MoE de menos de 100 millones de parametros dedicados especificamente al urdu, publicado con licencia CC-BY-4.0 y pesos en FP16 safetensors.

La arquitectura combina atencion agrupada (GQA), atencion global selectiva en capas concretas y expertos enrutados con top-2, lo que reduce el coste computacional por token frente a un transformer denso equivalente y facilita su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (12 capas, hidden size 512, GQA con 8 cabezas query y 2 KV, atencion local 4096 + global en capas 3, 7 y 11, RMSNorm pre-norm, RoPE theta 500.000, embeddings de entrada y salida atados) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones (1 experto compartido + top-2 de 6 expertos enrutados por capa) |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan versiones GGUF, INT8 ni INT4) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con hidden size 512. La atencion usa 8 cabezas query y 2 cabezas key-value (grouped-query attention), con ventana deslizante local de 4096 tokens en las capas locales y atencion global en las capas 3, 7 y 11 (indexadas desde 0). Cada capa contiene un experto compartido (siempre activo) y 6 expertos enrutados de los que se seleccionan los top-2 por token, con bloque SwiGLU de tamano intermedio 512. Se aplica RMSNorm en configuracion pre-norm, RoPE con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo. Los parametros se distribuyen asi: 66.060.288 en expertos, 24.576.000 en el embedding atado, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion. El router se regulariza con una perdida auxiliar de equilibrio de carga con coeficiente 0,01.

El entrenamiento se realizo desde cero (sin modelo base previo) con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4, 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradiente de 1,0, 131.072 tokens por paso optimizador y en torno a 4.769 pasos planificados, con un objetivo de 625 millones de tokens y precision mixta (bfloat16 o float16). Los datos provienen del dataset MSSE-Dataset-Urdu: los campos instruction y answer se unen con saltos de linea, cada documento se tokeniza terminado con el token eos y se empaqueta en secuencias de longitud fija. No se documento ninguna etapa de RLHF, DPO ni instruction tuning.

## Capacidades

- Generacion de texto autorregresiva en urdu, orientada a continuacion de contexto (modelo base, no instruction-tuned).
- Razonamiento y codigo: no disponible; la model card no documenta capacidades especificas ni resultados que las respalden.
- Matematicas: no disponible.
- Vision: no soportada.
- Tool calling y function calling: no documentado; al ser un modelo base sin instruction tuning, no se espera fiabilidad en este tipo de tareas.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el entrenamiento se limita al urdu; se esperan resultados debiles fuera de ese idioma.
- Capacidad especial: ninguna documentada (sin modo think, sin audio, sin vision).

## Casos de uso

- Investigacion sobre MoE de baja escala: permite estudiar dinamicas de enrutamiento, equilibrio de carga y eficiencia de parametros activos en un modelo de 100M entrenable en un solo equipo.
- Fine-tuning como base para dominio urdu: punto de partida para entrenamiento supervisado (SFT) en tareas concretas como clasificacion, resumen o generacion de respuestas en urdu, partiendo de un modelo preentrenado en el idioma.
- Experimentos academicos de tokenizacion y representaciones: el vocabulario de 48.000 entradas y el tokenizador MSSE-Tokenizer permiten analizar el comportamiento de embeddings en urdu.
- Prototipos de generacion de texto en urdu: util para validar pipelines de despliegue de modelos pequenos antes de escalar a modelos mayores.
- Pruebas de despliegue en hardware modesto: con ~98,6M de parametros FP16 (unos 0,2 GB de pesos), es adecuado para probar integraciones con frameworks de inferencia locales sin infraestructura GPU grande.
- Docencia y formacion practica: ejemplo didactico completo de arquitectura MoE con codigo propio (model.py) y configuracion documentada, util en cursos de machine learning.
- Evaluacion comparativa de la familia MSSE: sirve como variante 4 de una familia de 8 modelos con la misma configuracion, para experimentos controlados de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card informa de una perdida de entrenamiento aproximada de 2 a 3, un dato estimado por el autor que no permite evaluar calidad de salida. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks en urdu.

## Requisitos de hardware

- VRAM estimada: los pesos en FP16 ocupan aproximadamente 0,2 GB (98,6M de parametros); la inferencia completa con overhead de activaciones y KV cache en 2048 tokens requiere del orden de 1-2 GB de VRAM, aunque no hay mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card no especifica GPUs concretas. Para inferencia local basta una GPU de consumo como GTX 1660, RTX 3060 o superior.
- GPU de consumo: si cabe en GPUs consumer, incluso en modelos con 4-8 GB de VRAM, dado el tamano reducido del modelo.
- Opciones de despliegue: el modelo usa codigo propio (model.py) y no carga con AutoModelForCausalLM; la inferencia se realiza con PyTorch y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alif Urdu 04 100M (MSSE-100M-Urdu-4) | 98,55M | ~61M | 2048 entrenados / 8192 configurados | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face (familia) |
| MSSE-100M-Urdu-2 | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face (familia) |
| MSSE-100M-Urdu-3 | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face (familia) |

No se dispone de datos publicados sobre otros modelos comparables de 100M de parametros especializados en urdu en la informacion proporcionada; los modelos de la misma familia comparten configuracion y objetivo de 625M de tokens segun la model card.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones al no haber pasado por instruction tuning ni alineacion de seguridad.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado para un unico idioma (urdu); rendimiento debil fuera de ese idioma.
- Contexto real limitado a 2048 tokens de entrenamiento, aunque la configuracion admita hasta 8192; el modelo no fue entrenado por encima de 2048.
- Sin benchmarks publicados que respalden calidad; la perdida de entrenamiento (2-3) es estimada por el autor.
- Uso fuera de alcance: decisiones medicas, legales, financieras o de seguridad, y cualquier escenario donde un error pueda causar dano.
- Requiere codigo propio (model.py) para cargar los pesos, lo que limita la integracion con ecosistemas estandar como transformers Autoclas o llama.cpp.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; las recomendaciones de la model card sobre uso responsable son peticiones, no condiciones adicionales de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-04-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Modelo de la familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Modelo de la familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Modelo de la familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Modelo de la familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Modelo de la familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Modelo de la familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Modelo de la familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
