# mradermacher/PhoneAgent-0.8B-i1-GGUF

## Resumen

PhoneAgent-0.8B-i1-GGUF es una cuantizacion en formato GGUF del modelo PhoneAgent-0.8B, desarrollado originalmente por alexc09 y cuantizado por mradermacher. Se trata de un modelo compacto de aproximadamente 752 millones de parametros, disenado especificamente para tareas de tool calling y function calling en entornos de telefonia y dispositivos moviles (on-device). Su proposito es habilitar agentes conversacionales que puedan invocar funciones de forma estructurada en escenarios de atencion telefonica automatizada.

El modelo base esta orientado a la generacion de llamadas a herramientas (tool calling) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La version i1-GGUF incorpora cuantizaciones con imatrix, lo que mejora la calidad de los formatos de baja precision respecto a las cuantizaciones estaticas tradicionales.

Esta ficha se centra en la distribucion GGUF, que facilita el despliegue en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles. El modelo esta etiquetado como compatible con endpoints y como modelo conversacional, y el autor de la cuantizacion indica que el modelo base podria tener capacidades de vision (se mencionan archivos mmproj en el repositorio estatico), aunque no se confirma en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin confirmar) |
| Parametros totales | 752.393.024 (~0,75 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de archivo imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (752 millones) y las etiquetas del repositorio, se trata de un modelo transformer de pequeno tamano orientado a tareas de agente y tool calling. El modelo fue entrenado por alexc09 y el dataset asociado es `alexc09/PhoneAgent-data`, aunque no se especifican el numero de tokens ni la composicion del corpus.

La cuantizacion i1-GGUF realizada por mradermacher emplea un archivo imatrix para mejorar la calidad de los formatos de baja precision. Segun las notas del autor, las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y se recomienda i1-Q4_K_M como opcion equilibrada entre velocidad y calidad. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones tecnicas de decodificacion.

## Capacidades

- Tool calling y function calling: capacidad central del modelo, orientado a invocar funciones estructuradas.
- Generacion de texto conversacional en ingles.
- Disenado para despliegue on-device y en entornos de telefonia.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Posible soporte de vision segun la nota del cuantizador sobre archivos mmproj (no confirmado en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Agentes de atencion telefonica automatizada: el modelo puede gestionar la logica de invocacion de funciones para enrutar llamadas, consultar sistemas de CRM o activar servicios, gracias a su especializacion en tool calling.
- Asistentes de voz en dispositivos moviles: al ser un modelo de 0,75 mil millones de parametros, puede ejecutarse en el propio dispositivo para tareas de intencion y llamada a funciones sin depender de la nube.
- Automatizacion de flujos de telefonia (IVR): integracion en sistemas de respuesta interactiva de voz para decidir que accion ejecutar segun la peticion del usuario.
- Prototipado rapido de agentes conversacionales: el tamano reducido y la licencia Apache 2.0 permiten experimentar con bajo coste en entornos de desarrollo.
- Despliegue en hardware limitado: las cuantizaciones de 0,4 a 0,7 GB permiten ejecucion en CPU, Raspberry Pi o moviles de gama media mediante llama.cpp.
- Filtrado y clasificacion de intenciones en pipelines de telefonia: uso del modelo para determinar la funcion adecuada antes de invocar un servicio externo.
- Integracion en sistemas embebidos o edge computing: la baja huella de memoria facilita su inclusion en dispositivos con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (i1-IQ1_S) y 0,7 GB (i1-Q6_K) para los pesos cuantizados; el consumo real de memoria anade overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PhoneAgent-0.8B (este) | ~0,75 B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en tool calling y telefonia |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de alternativas en la documentacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tool calling con esquemas complejos.
- No se dispone de informacion sobre sesgos conocidos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de conversaciones largas.
- Las cuantizaciones de muy baja precision (IQ1, Q2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- La nota sobre capacidades de vision no esta confirmada; verificar antes de asumir soporte multimodal.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PhoneAgent-0.8B-GGUF
- Dataset: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PhoneAgent-0.8B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
