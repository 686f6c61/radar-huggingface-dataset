# MichielBuisman/granite-4.1-8b-10-adapters-compact-dutch-calibrated-gguf

## Resumen
Repositorio GGUF derivado de Granite 4.1 8B con una pila de 10 adaptadores LoRA (aLoRA) orientados a holandés, calibrados con una matriz de importancia (imatrix) en dicho idioma y empaquetados junto al modelo base. Lo publica el usuario MichielBuisman como un paquete compacto para despliegue local, con cuantizaciones Q4 y Q8 de los adaptadores y sin la versión no-imatrix. La model card indica que la versión Q4_XL con adaptadores Q8 cabe en una GPU de 8 GB, aunque "de forma incómoda".

El interés práctico está en que combina un modelo base denso de 8B con adaptadores especializados (entre ellos un adaptador de decisión actualizado a 4.1.2) y una cuantización calibrada específicamente para neerlandés, lo que permite ejecutar un asistente conversacional con capacidades de decisión y tool calling en hardware de consumo. El repositorio ocupa 38,2 GB, por lo que incluye múltiples variantes de cuantización además de los pesos.

No hay información verificada sobre el pipeline, los idiomas declarados ni los parámetros totales; el recuento de parámetros del campo de metadatos aparece sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Granite 4.1 8B) con adaptadores LoRA/aLoRA apilados; detalles no disponibles |
| Parametros totales | no disponible (el campo de metadatos está sin verificar; no inferir de él) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con variantes Q4 y Q8 (incluye Q4_XL y adaptadores en Q8); imatrix calibrada en holandés |
| Idiomas soportados | no disponibles en metadatos; la model card indica calibración y evaluación en holandés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El paquete se construye sobre Granite 4.1 8B, un transformer denso de 8B parámetros, al que se le aplican 10 adaptadores aLoRA. Según la model card, esta versión actualiza el adaptador de decisiones a 4.1.2, elimina la variante sin imatrix (el autor considera que la imatrix en holandés funciona correctamente), añade una cuantización Q8 del paquete de adaptadores para compensar la presencia de muchos ceros, e incorpora una variante Q4 sin degradación significativa en holandés. También se retiran el adaptador de citas y atribución de contexto y el de requisitos, por solapamiento con el de decisiones.

La calibración con imatrix en neerlandés es la innovación técnica principal: ajusta la cuantización a la distribución de activaciones del idioma objetivo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base o en los adaptadores.

## Capacidades
- Generación de texto conversacional en holandés, con calibración específica para ese idioma.
- Modo de decisión mediante adaptador dedicado (actualizado a 4.1.2); la model card advierte de que el disparador de invocación cambia y ya no se usa "### DECISION".
- Soporte de tool calling y function calling heredado del modelo base Granite (según la naturaleza del base; no detallado en la información disponible).
- Capacidad de razonamiento multi-paso y uso como agente, supeditada al adaptador de decisiones.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües del base no verificadas en este repositorio; el foco declarado es holandés.

## Casos de uso
- Asistente conversacional local en holandés: el paquete GGUF con imatrix neerlandesa permite desplegar un chatbot en una GPU de 8 GB, adecuado para prototipos y entornos de escritorio.
- Clasificación y enrutamiento de decisiones: el adaptador de decisiones 4.1.2 permite usar el modelo como decision-model para elegir acciones o rutas en flujos automatizados.
- Atención al cliente en neerlandés: conversaciones multi-turno con un modelo calibrado en el idioma, ejecutable en hardware modesto.
- Automatización de agentes con tool calling: integración en pipelines donde el modelo decide qué herramienta invocar y encadena pasos.
- Evaluación de cuantizaciones: el repositorio sirve para comparar Q4 frente a Q8 en holandés con adaptadores, útil para investigadores que estudian el impacto de la cuantización en idiomas de recursos medios.
- Despliegue en edge o estaciones de trabajo sin GPU dedicada de gama alta: la variante Q4_XL con adaptadores Q8 cabe en 8 GB de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma que la cuantización Q4 no produce degradación significativa en holandés, sin cifras.

## Requisitos de hardware
- VRAM estimada: según la model card, Q4_XL con adaptadores Q8 funciona en una GPU de 8 GB "de forma incómoda"; el resto de variantes requiere más memoria.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repo (38,2 GB) y las variantes incluidas, se espera que las versiones Q8 necesiten GPUs de 16 GB o más, aunque no está confirmado.
- Cabe en GPU de consumo: sí, al menos la variante Q4_XL en 8 GB según el autor.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y servidores basados en GGUF; la etiqueta `endpoints_compatible` sugiere soporte en endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este paquete (Granite 4.1 8B + 10 adaptadores, GGUF) | no disponible (base 8B) | no disponible | Apache 2.0 | Calibrado en holandés, adaptador de decisiones 4.1.2 |
| granite-switch-4.1-8b-13-adapters-dutch-calibrated-gguf | no disponible (base 8B) | no disponible | Apache 2.0 | Versión previa del mismo autor con 13 adaptadores |
| Granite 4.1 8B base (IBM) | 8B | no disponible en esta búsqueda | Apache 2.0 | Modelo base sin adaptadores ni calibración neerlandesa |

## Limitaciones y advertencias
- El recuento de parámetros del campo de metadatos está sin verificar; no debe usarse para estimar pesos ni VRAM.
- La model card advierte de que el disparador de invocación del adaptador de decisiones ha cambiado en 4.1.2; código antiguo con "### DECISION" dejará de funcionar.
- La variante Q4_XL en 8 GB funciona "de forma incómoda", por lo que puede haber problemas de memoria en producción.
- Se han eliminado adaptadores (citas/atribución de contexto y requisitos), por lo que esas capacidades no están presentes.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Idiomas soportados no declarados en metadatos; el rendimiento fuera del holandés no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Granite y de los adaptadores originales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MichielBuisman/granite-4.1-8b-10-adapters-compact-dutch-calibrated-gguf
- Versión previa del mismo autor: https://huggingface.co/MichielBuisman/granite-switch-4.1-8b-13-adapters-dutch-calibrated-gguf
- Model card del adaptador de decisiones: https://huggingface.co/ibm-granite/granitelib-core-r1.0/blob/main/decision/README.md
