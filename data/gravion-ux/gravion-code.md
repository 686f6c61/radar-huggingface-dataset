# gravion-ux/gravion-code

## Resumen

Gravion Code es un módulo de la plataforma modular Gravion AI, desarrollada por Priyanshu Kumar Thakur. Se presenta como un clasificador local de n-gramas dispersos (sparse n-gram classifier) de 598.934 parámetros, entrenado exclusivamente sobre un corpus semilla propio de 2.636 ejemplos y 183 clases de respuesta, orientado a tareas de código. No se trata de un modelo generativo de lenguaje en el sentido habitual, sino de un componente ligero de clasificación con fallback determinista.

El modelo se distribuye con licencia MIT y está diseñado para ejecutarse en CPU, de forma offline y sin necesidad de clave de API. Su ventana de contexto declarada es de 131.072 tokens, aunque el mecanismo interno de n-gramas y la ausencia de un transformer generativo hacen que esa cifra deba interpretarse con cautela respecto a la capacidad real de razonamiento sobre contextos largos.

Su relevancia es limitada dentro del ecosistema open source: con 0 descargas y 0 likes en el momento de la consulta, y sin información publicada sobre arquitectura transformer, tokenizador o benchmarks, debe considerarse un componente experimental o de nicho dentro de la suite Gravion AI, no un modelo de código de propósito general comparable a los modelos habituales de generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de n-gramas dispersos (sparse n-gram classifier); no se especifica arquitectura transformer |
| Parametros totales | 598.934 (contados a partir de los pesos cuantizados almacenados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado; no se detalla el esquema exacto |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos cuantizados; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe un clasificador de n-gramas dispersos con fallback determinista cuando no hay una coincidencia entrenada con confianza suficiente. El recuento de 598.934 parámetros proviene de los pesos cuantizados almacenados. No se especifica que sea un transformer, ni se detallan capas, dimensiones ocultas, mecanismo de atención ni tokenizador.

El entrenamiento se realizó únicamente con el corpus semilla propietario Gravion Code, compuesto por 2.636 ejemplos distribuidos en 183 clases de respuesta. No se indica el número de tokens de entrenamiento, la composición del dataset más allá de esa cifra, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de entradas de código en 183 clases de respuesta predefinidas, según el corpus semilla.
- Modo coder declarado por el autor, orientado a tareas de código dentro del ecosistema Gravion.
- Ejecución en CPU, offline y sin clave de API para el módulo local.
- Fallback determinista ante entradas sin coincidencia entrenada con confianza.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- Acceso completo a funcionalidades ampliadas mediante la API de Gravion AI (servicio externo).

## Casos de uso

- Clasificación de fragmentos de código en categorías predefinidas: el modelo puede asignar una entrada a una de las 183 clases del corpus semilla, útil para etiquetado rápido en local sin red.
- Enrutamiento ligero de consultas en un pipeline de soporte técnico: dado su tamaño inferior a 600.000 parámetros, puede ejecutarse en CPU para decidir a qué módulo derivar una consulta de código.
- Preprocesado offline en entornos air-gapped: al no requerir red ni clave de API, encaja en flujos donde no se permite tráfico externo.
- Filtrado o triaje previo antes de invocar un modelo generativo mayor: su bajo coste computacional permite descartar o etiquetar entradas antes de un paso más caro.
- Componente de demostración dentro de la plataforma Gravion AI: sirve para ilustrar el patrón de módulos locales de la suite junto a Gravion Canvas y Gravion Melody.
- Pruebas de integración de la API Gravion AI: el módulo local puede usarse para validar el cableado de la plataforma antes de escalar al acceso completo por API.
- Experimentación educativa sobre clasificadores de n-gramas: su tamaño reducido y licencia MIT facilitan su estudio y modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 598.934 parámetros cuantizados, el peso en memoria es de unos pocos megabytes.
- GPU recomendadas: no requiere GPU; está diseñado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ejecución local en CPU según la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño y la naturaleza del clasificador, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores de n-gramas de código con licencia MIT y este tamaño), ni datos de rendimiento que permitan una comparación rigurosa con modelos generativos de código.

## Limitaciones y advertencias

- No es un modelo generativo de lenguaje: no produce texto libre ni código nuevo, solo clasifica según clases entrenadas.
- Corpus de entrenamiento muy reducido (2.636 ejemplos, 183 clases), lo que limita la cobertura y generalización.
- La ventana de contexto declarada de 131.072 tokens no está respaldada por una arquitectura de atención documentada; debe tratarse con escepticismo.
- Riesgo de respuestas por fallback determinista cuando no hay coincidencia con confianza, lo que puede producir resultados poco útiles.
- No se documentan idiomas soportados ni evaluación de sesgos.
- Sin descargas ni likes en el momento de la consulta y sin benchmarks publicados: madurez y validación externa no demostradas.
- Licencia MIT permite uso comercial, pero la ausencia de documentación técnica dificulta su certificación en producción.
- El acceso a funcionalidades completas depende de la API externa de Gravion AI, lo que introduce dependencia de un servicio de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-code
- Listado principal de Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
