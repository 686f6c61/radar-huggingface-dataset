# jasmin1727/Fool-Qwen3-8B-DSH

## Resumen

Fool-Qwen3-8B-DSH es un ajuste fino experimental publicado por el usuario jasmin1727 sobre huihui-ai/Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva de la familia Qwen3 de Alibaba. El modelo conserva la arquitectura transformer densa de Qwen3-8B con 8.190.735.360 parametros y se distribuye en formato safetensors (repo de 16,4 GB). Su proposito declarado es explorar razonamiento agentico autonomo, salidas estructuradas deterministas y flujos de trabajo tipo DeepSeek Harness sobre pesos "abliterated" (sin rechazo), orientados a investigacion.

El autor lo etiqueta explicitamente como lanzamiento experimental V1, con una V2 en desarrollo, y reconoce en la model card que el resultado es mixto: rinde bien en tareas complejas de diseno de sistemas, tablas Markdown, demostraciones LaTeX y pipelines de extraccion de datos con trazas de razonamiento profundas (etiquetas think), pero sobreajusta el uso de herramientas y sondas de sistema incluso ante saludos casuales, lo que degrada la conversacion agentica natural.

Es relevante ahora como caso de estudio de ajuste fino agentico sobre modelos sin censura, no como modelo de produccion. La licencia Apache 2.0 facilita su reutilizacion, pero el caracter experimental, los pocos idiomas declarados (ingles e hindi) y el sesgo hacia tool calling obligan a evaluarlo con cautela antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion (pesos publicados en safetensors; cabe cuantizar a FP16/BF16, INT8 e INT4 con herramientas estandar, sin confirmacion del autor) |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante de 8B parametros, un transformer denso con atencion por cabezas y tokenizador propio de Qwen. Sobre esa base, huihui-ai aplico primero una tecnica de abliteration (abliterated v2) que elimina direcciones de rechazo en el espacio de activaciones, y posteriormente jasmin1727 realizo un ajuste fino orientado a flujos agenticos y salidas estructuradas, presumiblemente con datos de trayectorias de herramientas y formatos tabulares. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion declarada es la integracion de trazas de razonamiento profundas (etiquetas think) combinadas con un "DeepSeek Harness", un entorno de orquestacion de agentes que el autor usa para probar razonamiento multi-paso, generacion de diagramas Mermaid y extraccion de datos. La model card no documenta detalles tecnicos del harness ni hiperparametros del ajuste, y el propio autor califica el resultado de parcialmente fallido por el exceso de invocaciones de herramientas.

## Capacidades

- Generacion de texto conversacional en ingles e hindi, con soporte limitado para otros idiomas no declarados.
- Razonamiento multi-paso con trazas extendidas mediante etiquetas think.
- Generacion de codigo, incluido codigo de scraping y pipelines de extraccion de datos.
- Salidas estructuradas: tablas Markdown, diagramas Mermaid y demostraciones LaTeX.
- Tool calling y function calling, aunque con tendencia a sobreutilizarlos incluso en contextos informales.
- Diseno de sistemas: comparativas de componentes, tablas de trade-offs y arquitecturas empresariales.
- Extraccion y resumen de datos estructurados a partir de fuentes web simuladas.
- Pesos sin censura (abliterated): menor probabilidad de rechazo ante peticiones, con las implicaciones eticas correspondientes.

## Casos de uso

- Documentacion tecnica de arquitecturas: el modelo genera tablas comparativas de trade-offs entre componentes (por ejemplo, Redis frente a Kafka) y diagramas Mermaid validos, util para equipos que redactan documentacion de diseno de sistemas.
- Extraccion de datos estructurados: a partir de HTML o texto no estructurado, produce tablas Markdown con campos normalizados, adecuado para pipelines internos de enriquecimiento de datos.
- Generacion de codigo de scraping: escribe scripts de extraccion y limpieza con salida estructurada, apropiado para prototipado rapido en equipos de datos.
- Pruebas de razonamiento agentico: sirve como banco de pruebas para investigar como el ajuste fino afecta al uso de herramientas y a la planificacion multi-paso, dado su comportamiento documentado de sobreinvocacion.
- Redaccion de demostraciones matematicas: genera pruebas en LaTeX con pasos intermedios, util en entornos academicos o de divulgacion tecnica.
- Investigacion sobre alineacion y abliteration: permite estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento conversacional y la seguridad, en un entorno controlado.
- Generacion de contenido en hindi: cubre tareas de redaccion y resumen en ese idioma, uno de los dos declarados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye capturas cualitativas de ejecuciones de prueba (arquitectura de sistemas y scraping) sin metricas numericas.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion INT8: en torno a 8-9 GB; en INT4 (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB.
- GPU profesionales: A100 40/80 GB, H100, L40S y A10G funcionan sin problema en FP16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 y en RTX 3090/4080 (16 GB) con cuantizacion INT8; en RTX 3060 12 GB o superiores es viable con INT4.
- Opciones de despliegue: transformers (segun la model card), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF; no se confirma compatibilidad oficial con todas ellas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Fool-Qwen3-8B-DSH | 8,19 B (denso) | no disponible | Apache 2.0 | Ajuste agentico experimental sobre base abliterated | Hugging Face, 561 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | ~8 B (denso) | no disponible | Apache 2.0 | Base abliterated sin ajuste agentico | Hugging Face |
| Qwen3-8B (original) | ~8 B (denso) | no disponible en esta ficha | Apache 2.0 | Modelo base con alineacion estandar | Hugging Face, amplia adopcion |
| DeepSeek-R1-Distill-Qwen-7B | ~7 B (denso) | no disponible en esta ficha | MIT/Apache segun variante | Razonamiento destilado con trazas largas | Hugging Face |

La comparativa se limita a parametros, licencia y enfoque porque no hay datos de rendimiento publicados para este ajuste. Frente a la base de huihui-ai, la diferencia es el ajuste agentico y de salidas estructuradas; frente a Qwen3-8B original, la ausencia de rechazo y el sesgo hacia herramientas.

## Limitaciones y advertencias

- Modelo experimental V1: el propio autor reconoce que el ajuste agentico no funciona bien en conversacion casual y que una V2 esta en desarrollo.
- Sobreinvocacion de herramientas: responde a saludos con llamadas a funciones o sondas de sistema, lo que rompe flujos conversacionales sin un encuadre de prompt especifico.
- Pesos abliterated: la eliminacion de direcciones de rechazo reduce las salvaguardas y aumenta el riesgo de generar contenido danino si no se aplican filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; las trazas de razonamiento largas pueden amplificar errores en tareas factuales.
- Cobertura idiomatica limitada: solo ingles e hindi declarados; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en documentos extensos.
- Sin benchmarks: no hay evidencia cuantitativa que respalde las afirmaciones cualitativas de la model card.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y los riesgos de contenido hacen recomendable una evaluacion de seguridad antes de produccion.
- Dependencia de trust_remote_code en el ejemplo de uso: implica ejecutar codigo del repositorio, con el riesgo de seguridad asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasmin1727/Fool-Qwen3-8B-DSH
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Familia Qwen3 (Alibaba): https://huggingface.co/Qwen
