# macospowerpoi/Lithium

## Resumen

Lithium es un modelo de generacion de texto en formato GGUF publicado por el usuario macospowerpoi bajo el paraguas de la "estudio Heliotropic" (segun la model card). Esta disenado para ejecutarse en equipos domesticos: el unico archivo publicado, `lithium-1.gguf`, ocupa 2,8 GB y, segun el autor, cabe en una GPU de 4 GB de VRAM. Sus metadatos del Hub indican 4.326.350.848 parametros totales, lo que lo situa en la categoria de modelos pequenos de ~4B.

El modelo esta orientado a conversacion y asistencia en ruso e ingles, con enfasis en respuestas breves y naturales, ayuda con codigo, terminal y estudio, y una politica explicita de admitir cuando no sabe algo. Segun la model card, alimenta al asistente "Dofamin". Su relevancia actual es limitada pero clara: ofrece una alternativa ligera y con licencia Apache-2.0 para despliegues locales con llama.cpp, cuantizable mediante imatrix y compatible con endpoints OpenAI.

La informacion publicada es escasa: no se detallan arquitectura interna, datos de entrenamiento, contexto nativo ni resultados de benchmarks mas alla del ejemplo de ejecucion con `-c 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato GGUF para llama.cpp; no se especifica si es transformer denso, MoE u otra) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma nativa; el ejemplo de la model card usa 8192 tokens (`-c 8192`) |
| Tipos de cuantizacion | no disponible (se menciona el uso de imatrix en los tags para generar cuantizaciones) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lithium-1.gguf`, 2,8 GB) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo: la model card no indica si se trata de un transformer denso, un modelo con mezcla de expertos o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o tipo de tokenizador. Los metadatos del Hub solo confirman el pipeline de text-generation, el formato GGUF y el total de parametros (~4,3B).

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico detalle tecnico reseñable es que los tags incluyen `imatrix`, lo que sugiere que las cuantizaciones se generaron o se recomienda generarlas con matrices de importancia para mejorar la calidad en cuantizaciones bajas. La model card remite a los archivos `LICENSE` y `NOTICE` para "licencias e informacion de procedencia", pero ese contenido no esta incluido en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con estilo que el autor describe como vivo y breve.
- Asistencia con codigo, terminal y tareas de estudio.
- Capacidad declarada de reconocer desconocimiento ("habla sinceramente de que no sabe"), como mitigacion parcial de alucinaciones.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta).
- Multilingue: limitado a ruso e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente local de escritorio: ya es el caso de uso real documentado, el asistente "Dofamin", y el tamano de 2,8 GB permite mantenerlo residente en GPUs de 4 GB sin sacrificar apenas recursos.
- Chat conversacional en ruso en entornos sin conexion: con soporte nativo de ruso y despliegue via `llama-server --jinja`, puede servir como interfaz conversacional en maquinas personales sin acceso a APIs externas.
- Ayuda con comandos de terminal: la model card indica explicitamente que ayuda con terminal, por lo que es adecuado para explicar y sugerir comandos en un flujo de trabajo de escritorio.
- Apoyo al estudio: respuestas breves y directas lo hacen util para dudas puntuales de estudio sobre textos en ruso o ingles dentro de una ventana de 8192 tokens.
- Asistente de codigo en editor local via API compatible con endpoints: la etiqueta `endpoints_compatible` permite conectarlo a clientes que esperan la API de OpenAI Chat Completions a traves de llama.cpp server.
- Prototipado de aplicaciones con modelos pequenos en hardware domestico: su licencia Apache-2.0 facilita integrarlo en pruebas y demos sin restricciones comerciales.
- Evaluacion de cuantizaciones con imatrix: al publicarse con tag `imatrix`, puede usarse como caso de estudio para medir impacto de cuantizacion en modelos de ~4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 2,8 GB para el archivo GGUF completo; el autor indica que cabe en una GPU de 4 GB, dejando ~1 GB para contexto y overhead.
- GPU recomendadas: cualquier GPU de 4 GB de VRAM o superior; modelos como RTX 3050 (8 GB), RTX 4060 (8 GB) o superiores lo ejecutan con margen amplio. La model card no menciona A100, H100 ni RTX 4090.
- Consumer GPU: si, cabe en GPUs consumer de 4 GB en adelante.
- Opciones de despliegue: llama.cpp es el soporte principal (ejemplo oficial con `llama-server -m lithium-1.gguf --jinja -c 8192`); la etiqueta `endpoints_compatible` habilita clientes con API estilo OpenAI. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa numerica no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| Lithium | ~4,3B | no disponible (ejemplo con 8192) | Apache-2.0 | GGUF | no disponible |
| Alternativas ~4B (p. ej. familias Qwen/Llama de tamano equivalente) | ~4B | no disponible en esta ficha | variable | GGUF y safetensors | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo es pequeno y puede equivocarse, especialmente en nombres, fechas y codigo complejo; recomienda verificar lo importante.
- Ausencia total de datos sobre arquitectura y entrenamiento, lo que dificulta evaluar sesgos y trazabilidad.
- Cobertura limitada a ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Ventana de contexto efectiva no documentada: el ejemplo usa 8192 tokens, pero se desconoce el contexto nativo maximo entrenado.
- Licencia Apache-2.0 permitida para uso comercial, pero la model card remite a `LICENSE` y `NOTICE` para detalles de procedencia y restricciones adicionales no incluidos en la informacion disponible.
- Cero descargas y cero likes en el Hub, con publicacion muy reciente (26 de diciembre de 2026): no hay evidencia externa de calidad ni comunidad que la valide.
- No hay documentacion sobre tool calling, agentes o formatos de prompt recomendados, lo que puede generar comportamientos impredecibles al integrarlo en pipelines complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macospowerpoi/Lithium
- Sitio del asistente Dofamin: https://mark48729756.github.io/dofamin/
- Repositorio de llama.cpp (herramienta de ejecucion recomendada por la model card): no disponible como enlace en la informacion proporcionada.
