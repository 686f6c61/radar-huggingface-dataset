# edward56/g31-adjudge

## Resumen

g31-adjudge es un modelo de lenguaje publicado en Hugging Face por el usuario edward56 bajo licencia Apache 2.0. Se distribuye en formato safetensors con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano tipo 30B. La etiqueta "gemma4" sugiere que deriva de la familia Gemma de Google, aunque no se confirma oficialmente en la informacion disponible. El repositorio ocupa 62,6 GB y el acceso esta restringido: es necesario aceptar condiciones en Hugging Face para descargarlo.

El nombre "adjudge" apunta a un posible ajuste orientado a tareas de evaluacion, arbitraje o juicio (judging), aunque la model card no aporta detalles sobre el proceso de entrenamiento ni sobre el proposito concreto. No hay informacion publicada sobre pipeline, idiomas soportados, contexto ni benchmarks. El modelo se creo el 3 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha, lo que indica que es un lanzamiento muy reciente o de escasa difusion.

Dado que la informacion disponible es minima, esta ficha se limita a los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no se puede confirmar. Es relevante para desarrolladores que quieran evaluar un modelo de 31B con licencia permisiva, pero debe tratarse con cautela por la ausencia de documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta "gemma4" sugiere familia Gemma, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La etiqueta "gemma4" en el repositorio sugiere una relacion con la familia Gemma de Google, pero no hay confirmacion oficial ni detalles sobre si se trata de un transformer denso, un modelo MoE o una variante hibrida. Tampoco se conocen el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

El nombre "adjudge" podria indicar un ajuste fino orientado a tareas de evaluacion o arbitraje, pero esta hipotesis no esta respaldada por documentacion. No se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de 31B, sin confirmar en la model card.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de modelos y respuestas: por el nombre "adjudge", podria emplearse como modelo juez para puntuar o comparar salidas de otros modelos en pipelines de evaluacion automatica, aunque esta funcion no esta documentada.
- Experimentacion en investigacion: util como base de 31B con licencia Apache 2.0 para experimentos de ajuste fino y evaluacion comparativa, siempre que se acepte la condicion de acceso.
- Generacion de texto general: uso como modelo de chat o completado en prototipos, a validar empiricamente por la falta de benchmarks.
- Ajuste fino especifico de dominio: la licencia permisiva permite adaptarlo a tareas concretas (clasificacion, extraccion, resumen) mediante fine-tuning.
- Despliegue en infraestructura propia: el formato safetensors facilita su carga en frameworks como vLLM o TGI, aunque el tamano exige hardware adecuado.
- Base para destilacion o investigacion de alineacion: su tamano y licencia lo hacen candidato para estudios academicos, con la cautela de la ausencia de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62-63 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- Cuantizacion a 8 bits: en torno a 31-32 GB de VRAM, viable en una A100 40GB o en dos RTX 4090.
- Cuantizacion a 4 bits: en torno a 16-18 GB, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80GB, H100 80GB para precision completa; A100 40GB o configuraciones multi-GPU para 8 bits; consumer de gama alta (RTX 4090, RTX 3090) para 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas); transformers con accelerate para carga directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks |
|---|---|---|---|---|---|
| g31-adjudge | ~31,3B | no disponible | Apache 2.0 | restringido (gated) | no disponible |
| Gemma 2 27B | 27B | 8K (hasta 32K en variantes) | Gemma Terms | abierto | publicados |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | abierto | publicados |
| Mistral Small 24B | 24B | 32K-128K | Apache 2.0 | abierto | publicados |

La comparativa se ofrece a titulo orientativo por tamano y licencia; no se dispone de datos de rendimiento de g31-adjudge para una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan arquitectura, datos de entrenamiento, contexto ni idiomas.
- Sin benchmarks publicados: imposible evaluar su calidad frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion o CI/CD.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion no se puede acotar su magnitud.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos conocidos.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los terminos de acceso gated no impongan restricciones adicionales.
- Origen y trazabilidad inciertos: autor individual sin historial publico verificable; se recomienda auditoria antes de adoptarlo en produccion.
- Sin cuantizaciones oficiales: habria que generarlas localmente, con el coste y la validacion que ello implica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/edward56/g31-adjudge
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
