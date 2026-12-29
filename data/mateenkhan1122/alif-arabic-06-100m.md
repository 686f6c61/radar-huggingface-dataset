# Mateenkhan1122/alif-arabic-06-100m

## Resumen

MSSE-100M-Arabic-6 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (cuenta de Hugging Face `Mateenkhan1122`) y entrenado desde cero. Se trata de un transformer causal con arquitectura de mezcla de expertos (MoE) dispersa de aproximadamente 98,6 millones de parametros totales, de los cuales unos 61 millones estan activos por token. El autor lo publica como modelo base preentrenado, sin etapa de ajuste por instrucciones ni alineamiento de seguridad.

El modelo es relevante por su caracter didactico y de investigacion: combina una arquitectura MoE con atencion multi-escala (ventanas locales deslizantes y capas de atencion global) en un tamano que cabe en cualquier GPU de consumo. Su vocabulario de 48.000 tokens, la secuencia de entrenamiento de 2048 tokens y la configuracion de hasta 8192 tokens lo sitúan en el segmento de modelos pequenos para experimentacion en lenguas de bajos recursos. El repositorio ocupa 0,2 GB en safetensors FP16 y utiliza codigo propio (`model.py`), por lo que no se carga con `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE dispersa con atencion multi-escala (GQA) |
| Parametros totales | 98.550.272 |
| Parametros activos | aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados (maximo configurado 8192) |
| Tipos de cuantizacion | FP16 (safetensors); no disponible cuantizaciones GGUF o de 4/8 bits |
| Idiomas soportados | arabe (ar) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con tamano oculto de 512, 8 cabezas de consulta y 2 cabezas clave-valor (atencion por grupos, GQA). En cuanto a la atencion multi-escala, las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) emplean atencion global; dado que las secuencias de entrenamiento fueron de 2048 tokens, nunca se superó la ventana local durante el entrenamiento. Cada capa contiene un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los 2 mejores por token, con bloques SwiGLU de tamano intermedio 512. El router utilza una perdida auxiliar de balance de carga con coeficiente 0,01. El resto del bloque es convencional: RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo.

El reparto de parametros es el siguiente: expertos en todas las capas 66.060.288, embeddings de tokens (atados) 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800. El entrenamiento usa AdamW con betas (0,9; 0,95), tasa de aprendizaje maxima de 6e-4, 200 pasos de calentamiento y decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradiente de 1,0, 131.072 tokens por paso de optimizador y un objetivo de unos 4.769 pasos, lo que suma 625 millones de tokens. Se empleo precision mixta (bfloat16 o float16) y semilla de inicializacion 1234, compartida por toda la familia. El preprocesado une los campos de cada registro (incluidos instruction y answer) con saltos de linea, tokeniza cada documento, lo termina con `</s>` y empaqueta en secuencias de longitud fija. No consta etapa de RLHF, DPO ni ajuste por instrucciones. El tokenizador es `mateenkhan1122/MSSE-Tokenizer` (vocabulario de 48.000 tokens).

## Capacidades

- Generacion de texto autoregresiva en arabe a partir de un prompt.
- Modelo base preentrenado: puede continuar texto, pero no esta alineado para seguir instrucciones.
- Razonamiento y matematicas basicas de forma emergente, sin garantia de calidad dada la escala y los datos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado para agentes ni razonamiento multi-paso.
- Capacidad multilingue no documentada; el autor advierte de resultados debiles fuera del arabe.
- No es multimodal (no hay vision ni audio) y no tiene modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigacion sobre modelos MoE pequenos: sirve como banco de pruebas reproducible para estudiar enrutamiento, perdida de balance de carga y el efecto de la atencion multi-escala en una escala manejable de 98,6 millones de parametros.
- Educacion y practicas de formacion: permite entrenar, evaluar y depurar un modelo de lenguaje completo desde cero en una unica GPU, incluyendo el tokenizador y el pipeline de datos empaquetados.
- Punto de partida para ajuste fino: el modelo base y su codigo propio (`model.py`) permiten aplicar continued pretraining o supervisado sobre corpus arabes especificos, respetando la licencia CC BY 4.0.
- Generacion de texto arabe en entornos de bajos recursos: con 61 millones de parametros activos y pesos FP16 de 0,2 GB, puede ejecutarse en CPU o en GPU de gama baja para prototipos de completado de texto.
- Estudio de tokenizacion en arabe: el tokenizador de 48.000 tokens del mismo autor permite analizar cobertura y eficiencia de representacion en arabe frente a otros tokenizadores.
- Evaluacion comparativa de arquitecturas: la familia MSSE incluye variantes en urdu y arabe con el mismo presupuesto de 625 millones de tokens, lo que facilita experimentos controlados de transferencia entre lenguas de bajos recursos.
- Filtrado o preetiquetado de corpus: como modelo de lenguaje base puede puntuar perplejidad de fragmentos arabes para detectar texto anomalo, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de entrenamiento de entre 2 y 3, que no permite inferir calidad de salida.

| Metrica | Valor | Nota |
|---|---|---|
| Perdida de entrenamiento | aproximadamente 2-3 | cifra aproximada del autor |
| MMLU | no disponible | - |
| HumanEval | no disponible | - |
| GSM8K | no disponible | - |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,2 GB en FP16 (98,6 millones de parametros), mas el estado de la cache KV; con contexto de 2048 tokens y GQA (2 cabezas KV) el consumo adicional es minimo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier modelo actual (GTX 1050 Ti, RTX 3060, RTX 4090, etc.), e incluso en equipos integrados.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM` ni con vLLM, TGI o llama.cpp de forma nativa, porque usa codigo propio (`model.py`) y no se han publicado pesos en GGUF; el uso previsto es cargar `model.safetensors` con `safetensors` y ejecutar el codigo del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Arabic-6 | 98,6 M totales / ~61 M activos | 2048 entrenado (8192 configurado) | sin benchmarks; perdida 2-3 | CC BY 4.0 | Hugging Face |
| MSSE-100M-Urdu-1 a -8 | ~98,6 M totales | 2048 entrenado | sin benchmarks | CC BY 4.0 | Hugging Face |
| Otros modelos arabes de ~100 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: puede no obedecer ordenes y producir texto falso, repetitivo o incoherente.
- Riesgo de alucinacion alto por la escala y los datos; no debe usarse para decisiones medicas, legales, financieras o de seguridad.
- Entrenado solo para la categoria arabe; se esperan resultados debiles en otros idiomas.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en el dataset de entrenamiento.
- Capacidad de contexto real de 2048 tokens: aunque la configuracion admite 8192, no se entreno mas alla de 2048 y no se ha verificado el comportamiento en contextos mayores.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; las peticiones de uso responsable del autor no anaden condiciones a la licencia.
- Caveat de produccion: al usar codigo propio (`model.py`) y no integrarse con herramientas estandar de inferencia (vLLM, llama.cpp, TGI), la integracion y el mantenimiento corren a cargo del usuario.
- El repositorio tiene 137 descargas y 0 likes; no existe literatura independiente que valide la calidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-06-100m
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
