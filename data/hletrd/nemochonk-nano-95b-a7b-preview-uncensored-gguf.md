# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hletrd bajo la licencia Mistral 5 Ecosystem Open Weight License. El modelo base pertenece a la familia Mistral y presenta una arquitectura de mezcla de expertos (MoE) con 95 192 439 439 parametros totales, de los cuales solo una fraccion (indicada como A7B) permanece activa por token, lo que lo situa en la categoria de modelos dispersos orientados a despliegue eficiente en inferencia.

Este repositorio ofrece una version "uncensored" o "abliterated", es decir, una variante en la que se han mitigado los mecanismos de rechazo del modelo base para reducir las negativas ante peticiones sensibles. La cuantizacion se ha generado con llama.cpp usando imatrix (matriz de importancia) y el formato MXFP4, lo que la hace compatible con llama.cpp y con endpoints compatibles. Se ha actualizado el 31 de diciembre de 2026 y acumula 15 734 descargas y 5 likes.

El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El tamano total del repositorio es de 246,4 GB, reflejo de los multiples ficheros GGUF con distintos niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral; detalles internos no disponibles |
| Parametros totales | 95 192 439 439 |
| Parametros activos | 7B (segun nomenclatura A7B; porcentaje exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con MXFP4 e imatrix; niveles adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, emplea una arquitectura transformer con mezcla de expertos segun la nomenclatura del titulo (A7B indica activacion de aproximadamente 7 mil millones de parametros por token frente a 95 mil millones totales). El detalle concreto de numero de expertos, capacidad de ruteo, capas y dimensiones no esta disponible en la informacion proporcionada.

El repositorio corresponde a una cuantizacion posterior en GGUF generada mediante llama.cpp con matrices de importancia (imatrix), destinada a reducir el peso de los pesos y facilitar su ejecucion en hardware con memoria limitada. La variante es "uncensored/abliterated", lo que implica una intervencion sobre los pesos del modelo base para atenuar los comportamientos de rechazo; el procedimiento exacto, el dataset y el proceso de entrenamiento original no se documentan en la informacion disponible.

## Capacidades

- Generacion de texto y tareas conversacionales propias de un modelo de lenguaje.
- Razonamiento y generacion de codigo: asumibles por su categoria de modelo base, aunque no hay documentacion especifica en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agentes y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: no disponible; no se enumeran idiomas soportados.
- Comportamiento reducido de rechazo (abliterated/uncensored) ante peticiones sensibles, segun la etiqueta del repositorio.
- Compatibilidad con despliegues tipo endpoint (etiqueta endpoints_compatible) y con llama.cpp.

## Casos de uso

- Inferencia local con llama.cpp: el modelo se distribuye en GGUF y se ha cuantizado con imatrix, pensado para ejecutarse en entornos locales y servidores con llama.cpp.
- Evaluacion y estudio de modelos MoE abiertos: util para investigadores que quieren analizar el comportamiento de un modelo MoE de ~95B con 7B activos y estudiar el efecto de la cuantizacion MXFP4.
- Investigacion sobre modelos abliterated: permite estudiar como se alteran las distribuciones de peso y el comportamiento de rechazo tras la ablacion.
- Prototipado de agentes conversacionales: su caracteristica conversational y la etiqueta text-generation lo hacen apto para experimentos de dialogos de investigacion, aunque sin garantia documentada de tool calling.
- Experimentos de atencion al cliente o generacion creativa sin filtros: el modelo busca reducir negativas, por lo que puede usarse en entornos controlados y con supervision humana para tareas creativas.
- Despliegue en infraestructura con memoria limitada: al tener solo ~7B activos, la inferencia puede dise arse para cargar menos parametros por token, aunque el repo pesa 246,4 GB y el modelo completo sigue siendo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no hay cifras publicadas; con 95 192 439 439 parametros totales, cargar los pesos completos en 16 bits supera ampliamente cualquier GPU de consumo, y el repo GGUF de 246,4 GB sugiere requisitos de memoria muy elevados para los niveles de cuantizacion mas altos.
- Memoria por token activo: ~7B activos segun la nomenclatura A7B, lo que reduce el coste computacional, pero el modelo completo debe residir en memoria o descargarse bajo demanda segun la implementacion.
- GPU recomendadas: no disponibles; para un modelo de esta escala son necesarias GPUs de centro de datos (A100, H100 u similares) para cargar los pesos completos; en GPU de consumo solo serian viables cuantizaciones muy agresivas, sin datos confirmados.
- Despliegue: llama.cpp (formato GGUF y pipeline llama.cpp), con compatibilidad de endpoints; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- El repositorio esta restringido (gated): es obligatorio aceptar los terminos en Hugging Face antes de descargar.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones adicionales al uso comercial; debe revisarse el texto completo antes de desplegar.
- La variante es uncensored/abliterated, lo que implica riesgo de generar contenido sensible, ofensivo o inadecuado; se recomienda supervisión humana y filtros externos en producción.
- Riesgo de alucinacion no cuantificado; no hay benchmarks ni evaluacion de seguridad publicados en la informacion disponible.
- No se documentan idiomas soportados, longitud de contexto ni soporte de tool calling, lo que limita su uso en aplicaciones que dependan de esas capacidades.
- El tamano del repositorio (246,4 GB) y el numero total de parametros (~95B) exigen infraestructura de memoria considerable, superior a GPUs de consumo en la mayoria de configuraciones.
- No hay datos de calidad, cuantizacion exacta por fichero ni compatibilidad verificada con plataformas de servido aparte de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
