# alphaedge-ai/mbart-large-50-tgl-32768

## Resumen

mbart-large-50-tgl-32768 es una versión recortada (trimmed) de facebook/mbart-large-50, el modelo encoder-decoder multilingüe de traducción y generación texto-a-texto de Meta AI. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.054 tokens a 32.768, lo que disminuye el número de parámetros de 611,1 M a 388,4 M (un 36,44% menos) y el tamaño en disco a 1,6 GB. La reducción se ha optimizado para tagalo (código de idioma `tl`), eliminando los tokens poco frecuentes en ese idioma.

El recorte se realizó con el método de trimming documentado por Hugging Face, usando 110.351 textos del dataset lbourdois/fineweb-2-trimming para identificar qué tokens del vocabulario conservar. Se mantienen los 52 códigos de idioma de mBART-50 y el token `<mask>`, así como el formato de tokenizer original `[lang_code] X [eos]`. La arquitectura subyacente sigue siendo la de mBART-50: un transformer encoder-decoder con atención completa, pensado para traducción y generación condicionada.

Su relevancia práctica es de eficiencia: ofrece una huella de memoria un 36% menor que el modelo original con un vocabulario adaptado al tagalo, lo que facilita el despliegue en entornos con recursos limitados. La contrapartida es que el rendimiento en otros idiomas puede degradarse, ya que se han eliminado tokens que no son frecuentes en tagalo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relación "quantized" con el modelo base por reducción de vocabulario) |
| Idiomas soportados | tl (tagalo); se conservan los 52 códigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de 12 capas en encoder y 12 en decoder, con atención completa y 388,4 M de parámetros tras el recorte. No se ha reentrenado desde cero; el proceso de trimming elimina filas de la matriz de embeddings de entrada y columnas de la matriz de salida correspondientes a tokens descartados, manteniendo intactos el resto de pesos. El vocabulario resultante tiene 32.768 tokens, una reducción del 86,90% respecto a los 250.054 originales.

La selección de tokens se basó en la frecuencia de aparición en 110.351 textos del dataset lbourdois/fineweb-2-trimming, orientado al tagalo. Se preservan los 52 códigos de idioma de mBART-50 (`ar_AR` … `sl_SI`) y el token `<mask>`, y se mantiene el formato de tokenizer `[lang_code] X [eos]`. No se documentan fases de RLHF, DPO ni ajuste fino adicional en la información disponible.

## Capacidades

- Generación de texto texto-a-texto (pipeline text2text-generation) en tagalo.
- Traducción entre idiomas mediante los códigos de idioma de mBART-50, aunque el rendimiento fuera del tagalo puede verse afectado por el recorte de vocabulario.
- Generación condicionada con token `<mask>` para tareas de infilling y denoising.
- Soporte de los 52 códigos de idioma del modelo base en el tokenizer.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción tagalo-inglés y tagalo-castellano en aplicaciones web: el modelo conserva los códigos de idioma de mBART-50 y un vocabulario optimizado para tagalo, lo que permite traducir texto de forma eficiente con una huella de memoria reducida.
- Generación de resúmenes y paráfrasis en tagalo: el formato encoder-decoder texto-a-texto permite condicionar la salida con el código de idioma `tl` y producir resúmenes de documentos o noticias.
- Procesamiento de contenido generado por usuarios en plataformas con audiencia filipina: el modelo puede normalizar, reformular o clasificar texto en tagalo dentro de pipelines de moderación.
- Despliegue en entornos con recursos limitados: con 388 M de parámetros y 1,6 GB en safetensors, cabe en GPUs de consumo y en servidores de gama baja, lo que facilita la inferencia en producción para tareas de traducción y generación.
- Localización de interfaces y documentación: se puede integrar en pipelines de CI/CD para traducir cadenas de texto en tagalo antes de publicar versiones de producto.
- Investigación sobre eficiencia de vocabulario: sirve como caso de estudio reproducible del método de trimming aplicado a modelos multilingües, con métricas de reducción documentadas (86,90% de vocabulario, 36,44% de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB de pesos más memoria de activaciones; en FP16/BF16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como RTX 3060, RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en FP16.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM, TGI y llama.cpp (si se convierte a GGUF); no se documenta compatibilidad específica con Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-large-50-tgl-32768 | 388,4 M | no disponible | tl (52 códigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-tl-en | no disponible | no disponible | tl-en | no disponible | Hugging Face |

El modelo recortado ofrece un 36,44% menos de parámetros que el mBART-50 original a cambio de un vocabulario especializado en tagalo. Frente a modelos de traducción dedicados como opus-mt-tl-en, mantiene la flexibilidad de los 52 códigos de idioma de mBART-50, aunque con posible degradación fuera del tagalo.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para tagalo; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en la selección.
- Riesgo de alucinación inherente a los modelos generativos encoder-decoder; no se documentan evaluaciones de fidelidad.
- La longitud de contexto no está especificada en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero se recomienda revisar la licencia del modelo base facebook/mbart-large-50.
- El modelo tiene 32 descargas y 0 likes en el Hub, lo que indica poca validación comunitaria; conviene evaluar su calidad antes de usarlo en producción.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tgl-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
