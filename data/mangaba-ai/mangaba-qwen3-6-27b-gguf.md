# mangaba-ai/Mangaba-Qwen3.6-27B-GGUF

## Resumen

Mangaba-Qwen3.6-27B-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.6-27B, publicada por mangaba-ai (Mangaba AI, empresa brasileira). El repositorio contiene pesos cuantizados listos para ejecutarse localmente con llama.cpp, LM Studio, Ollama o el Mangaba Gateway, orientados a inferencia en CPU y Apple Silicon.

El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 27B, coherente con la nomenclatura), y el repositorio GGUF ocupa 17,6 GB. La cuantizacion se deriva del trabajo del equipo Unsloth y utiliza imatrix, una tecnica de calibracion de cuantizacion que reduce la perdida de calidad en modelos de gran tamano.

Es relevante porque ofrece una alternativa cuantizada y ligera de un modelo de 27B con licencia Apache 2.0, orientada al mercado lusofono (portugues de Brasil e ingles), lo que permite despliegue on-premises y local sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | pt (portugues), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.6-27B (tipo de transformer, atencion, composicion del dataset de entrenamiento o uso de RLHF/DPO). El repositorio publica exclusivamente una cuantizacion GGUF derivada del trabajo del equipo Unsloth, con calibracion mediante imatrix para preservar la calidad durante la cuantizacion.

No se documentan en la informacion proporcionada los datos de entrenamiento, el numero de tokens, la composicion del dataset ni innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Soporte multilingue en portugues (portugues de Brasil) e ingles.
- Compatible con endpoints (etiqueta endpoints_compatible) y con llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.
- No se especifican capacidades de codigo o matematicas mas alla de lo implicito en un modelo de texto de proposito general.

## Casos de uso

- Inferencia local en CPU o Apple Silicon: el formato GGUF con cuantizacion imatrix permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, LM Studio u Ollama, reduciendo el coste de infraestructura.
- Asistentes conversacionales en portugues de Brasil: el modelo soporta pt y en, por lo que es adecuado para atencion al cliente o asistentes internos en empresas brasileiras, ejecutandose on-premises.
- Despliegue on-premises con soberania de datos: Mangaba AI posiciona el modelo para empresas brasileiras que requieren que los datos permanezcan en datacenters locales, evitando el envio a servicios en la nube.
- Prototipado rapido de aplicaciones de texto: la descarga directa con `hf download` y la integracion con llama.cpp facilitan pruebas de concepto sin infraestructura de GPU.
- Generacion de texto en entornos con memoria limitada: el tamano del repositorio (17,6 GB) y las cuantizaciones GGUF permiten ajustar el nivel de cuantizacion a la memoria disponible del equipo.
- Integracion en el Mangaba Gateway: el modelo forma parte de la coleccion GGUF de Mangaba AI y es compatible con su gateway, por lo que puede desplegarse como parte de un stack gestionado.
- Base para ajuste o evaluacion en lusofono: al ser un modelo base cuantizado con licencia Apache 2.0, puede servir como referencia para comparar calidad de cuantizacion frente al modelo original en tareas en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 17,6 GB, lo que da una referencia del espacio en disco y memoria necesario segun la cuantizacion elegida.
- Los metadatos indican uso recomendado para inferencia local en CPU y Apple Silicon.
- No se detalla la VRAM exacta necesaria por cuantizacion en la informacion proporcionada.
- Opciones de despliegue mencionadas: llama.cpp (`llama-cli -hf mangaba-ai/Mangaba-Qwen3.6-27B-GGUF`), LM Studio, Ollama y Mangaba Gateway.
- No se documentan GPU recomendadas ni latencia o throughput estimados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no se dispone de evaluaciones especificas del repositorio.
- Limitaciones de idioma: solo se declaran portugues e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Restricciones de licencia: el modelo base y la cuantizacion se publican bajo Apache 2.0, que permite uso comercial. La model card indica que la cuantizacion y el card son propiedad intelectual de Mangaba AI, aunque la licencia del modelo base (Apache 2.0) permite uso comercial.
- El modelo es una cuantizacion derivada: el rendimiento puede diferir del modelo original Qwen/Qwen3.6-27B, especialmente en cuantizaciones agresivas.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; si se requiere esas funciones, deben verificarse experimentalmente.
- La model card menciona que la cuantizacion deriva del trabajo de Unsloth con atribucion mantenida; conviene revisar los terminos exactos en caso de redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Coleccion GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Web de Mangaba AI: https://www.mangaba.ia.br
- Perfil de Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
