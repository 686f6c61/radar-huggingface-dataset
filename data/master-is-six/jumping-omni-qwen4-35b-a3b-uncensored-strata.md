# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata es una cuantizacion y post-entrenamiento del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario master-is-six en Hugging Face. Se distribuye en formato GGUF bajo el esquema de cuantizacion propietario "strata-v1.2" (variante q4-lite) y anade una capa de post-entrenamiento (SFT y RL) orientada a eliminar los filtros de rechazo del modelo base, de ahi la etiqueta "Uncensored". El pipeline declarado es image-text-to-text, por lo que conserva capacidades multimodales de vision.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token (denominacion 35B-A3B), aunque los safetensors del repo declaran 20.480.395.008 parametros reales, lo que sugiere una discrepancia entre el nombre comercial y el recuento efectivo de pesos. Incorpora soporte de decodificacion multi-token (MTP) segun los tags, y los idiomas declarados son ingles y chino.

Su relevancia actual reside en dos factores: por un lado, ofrece una via de despliegue de un MoE de gran tamano en hardware mas modesto gracias a la cuantizacion q4-lite; por otro, el post-entrenamiento "uncensored" lo hace atractivo para investigacion sobre alineamiento, red-teaming y casos de uso donde los rechazos del modelo base resultan limitantes. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con decodificacion multi-token (MTP) |
| Parametros totales | 20.480.395.008 (segun safetensors); nombre comercial 35B |
| Parametros activos | aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4-lite (esquema strata-v1.2); formato GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria strata); repo de 96,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Transformer con capas Mixture-of-Experts, en la que solo una fraccion de los expertos (aproximadamente 3B parametros) se activa por token, reduciendo el coste computacional de inferencia frente a un modelo denso del mismo tamano nominal. Los tags indican soporte de decodificacion multi-token (MTP), una tecnica que permite predecir varios tokens por paso y mejora el throughput en generacion. El pipeline image-text-to-text confirma que el modelo conserva la torre de vision del base y acepta entradas de imagen y texto.

Sobre el entrenamiento del modelo base no se proporciona informacion en la ficha de Hugging Face (numero de tokens, composicion del dataset, uso de RLHF/DPO). El autor declara un post-entrenamiento propio mediante SFT y RL ("post-trained", "sft", "rl", "enhanced-reference"), cuyo objetivo explicito es eliminar los comportamientos de rechazo del modelo original. La cuantizacion se realiza con un esquema denominado "tensor-transplant" dentro de strata-v1.2, que segun la nomenclatura del autor reasigna tensores durante la conversion a q4-lite; no se detalla la metodologia exacta ni las metricas de degradacion introducidas.

## Capacidades

- Generacion de texto y razonamiento multi-turno en ingles y chino.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, VQA y tareas que combinan entrada visual con instrucciones textuales.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen4.
- Post-entrenamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base filtraria.
- Soporte de decodificacion multi-token (MTP) para acelerar la generacion.
- Capacidades de tool calling y function calling: no confirmadas explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y red-teaming: el post-entrenamiento sin censura permite estudiar como se comporta un MoE grande cuando se relajan los filtros, comparando respuestas con el modelo base y midiendo tasas de rechazo y toxicidad.
- Despliegue en hardware de gama alta de consumo: la cuantizacion q4-lite reduce el peso a un rango manejable para estaciones con 24-48 GB de VRAM, permitiendo ejecutar un MoE de 35B nominales en local con llama.cpp o motores compatibles con GGUF.
- Asistentes multimodales en local: al conservar el pipeline image-text-to-text, puede usarse para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados sin enviar datos a la nube.
- Generacion de codigo en pipelines internos: hereda las capacidades de programacion de Qwen4 y puede integrarse en entornos de desarrollo con requisitos de privacidad, siempre que se validen las salidas.
- Procesamiento de documentacion tecnica bilingue en ingles y chino: util para equipos que trabajan con documentacion en ambos idiomas y necesitan resumenes o traduccion asistida.
- Prototipado de agentes de investigacion: la ventana de contexto no esta documentada, por lo que su uso en agentes con historiales largos requiere validacion previa; aun asi, el bajo numero de parametros activos reduce la latencia por token frente a modelos densos.
- Experimentacion academica con cuantizacion strata: el repo sirve como referencia para evaluar la perdida de calidad del esquema q4-lite frente a pesos originales en tareas de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 96,9 GB, aunque la variante q4-lite deberia reducir el peso efectivo; no se especifica el tamano exacto del archivo cuantizado. Como referencia, un MoE de 35B en q4 suele requerir entre 20 y 30 GB de VRAM o memoria unificada, pero este dato no esta confirmado para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repo, se necesitarian GPU con 48 GB o mas (A6000, A100 80 GB, H100) para cargar los pesos sin cuantizar; la variante q4-lite podria caber en RTX 4090 (24 GB) o RTX 5090 segun el tamano final del archivo, extremo no verificado.
- Cabe en GPU de consumo: probablemente en RTX 4090 o superiores con la cuantizacion q4-lite, sujeto a confirmacion del tamano del archivo GGUF.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; la libreria declarada es "strata", por lo que puede requerir herramientas especificas del autor. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible. El uso de MTP y de solo 3B parametros activos sugiere una latencia por token inferior a la de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata | 20,48B (nominal 35B) | ~3B | no disponible | apache-2.0 | GGUF (strata) |
| Qwen4-35B-A3B (base) | 35B nominales | ~3B | no disponible | apache-2.0 | safetensors |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (sin cuantizar) | 35B nominales | ~3B | no disponible | apache-2.0 | safetensors |

La comparativa con alternativas de otros fabricantes (por ejemplo, MoE de tamano similar de Mistral o DeepSeek) no esta disponible en la informacion proporcionada. La diferencia principal frente al base es el post-entrenamiento sin censura y la cuantizacion q4-lite; el rendimiento comparativo no puede evaluarse sin benchmarks publicados.

## Limitaciones y advertencias

- El post-entrenamiento "uncensored" elimina filtros de rechazo, lo que incrementa el riesgo de generar contenido toxico, ilegal o danino; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el post-entrenamiento con RL puede agravar la confianza en respuestas incorrectas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo sin pruebas previas.
- La cuantizacion q4-lite puede degradar la calidad respecto a los pesos originales; no se publican metricas de la perdida introducida.
- Discrepancia entre el nombre comercial (35B) y los parametros reales declarados (20,48B), lo que puede inducir a error en la planificacion de recursos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Licencia apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del contenido generado sin censura.
- Dependencia de la libreria "strata" y del esquema propietario del autor; la compatibilidad con ecosistemas estandar (vLLM, TGI) no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin cuantizar del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Paper, blog o repositorio del esquema strata: no disponible en la informacion proporcionada.
