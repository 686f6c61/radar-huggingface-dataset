# kurkuriyowu/TLM1.3

## Resumen

TLM1.3 es una version en formato GGUF de un modelo de la familia Gemma 2 de 2B parametros, publicada por el usuario kurkuriyowu en Hugging Face y convertida mediante Unsloth. El repositorio contiene un unico fichero de pesos cuantizado (`gemma-2-2b-it.Q2_K_L.gguf`) y esta orientado al uso conversacional en local con llama.cpp, lo que encaja con la etiqueta `conversational` y los tags `llama-cpp` y `gguf`.

Los metadatos del Hub indican 2.614.341.888 parametros y un tamano de repositorio de 1,2 GB, coherente con una cuantizacion Q2_K_L de un modelo de ~2,6B. La model card es minimalista: solo documenta la conversion a GGUF, comandos de ejemplo para llama.cpp y el nombre del fichero. No se aportan datos sobre datos de entrenamiento, licencia, idiomas ni benchmarks.

Su relevancia practica es acotada: sirve como paquete listo para ejecutar un Gemma 2 2B instruido en equipos con muy poca memoria, pero al no declarar licencia ni informacion de entrenamiento, no esta listo para uso en produccion sin verificaciones adicionales por parte del desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 2 (inferido de los tags `gemma2`; detalles no disponibles en la ficha) |
| Parametros totales | 2.614.341.888 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K_L (unico fichero publicado: `gemma-2-2b-it.Q2_K_L.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversion realizada con Unsloth) |

## Arquitectura y entrenamiento

Los tags del repositorio identifican el modelo como `gemma2`, lo que apunta a la arquitectura transformer de la familia Gemma 2 de Google. El autor no documenta en la model card ni la arquitectura exacta de esta build (atencion local/global, atenciones alternas con ventana deslizante e intervencion de logits, GQA) ni los datos de entrenamiento del modelo base. Tampoco hay informacion sobre fases de instruccion, RLHF, DPO ni cualquier otro proceso de alineamiento aplicado.

La unica innovacion tecnica documentada es la propia conversion: el autor indica que el modelo se convirtio a GGUF usando Unsloth y que el resultado es compatible con llama.cpp/llama-cpp. No hay datos sobre calibracion del Q2_K_L, composicion del dataset, tokens de entrenamiento ni metodologia de cuantizacion.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el sufijo `-it` del fichero indican un modelo ajustado para conversaciones.
- Ejecucion local con llama.cpp: la model card proporciona el comando `llama-cli -hf kurkuriyowu/TLM1.3 --jinja` con soporte de plantillas Jinja.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion publicada.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en equipos con poca VRAM: el fichero Q2_K_L ocupa aproximadamente 1,2 GB en disco, por lo que puede cargarse en CPU o en GPUs con 2-4 GB de memoria libre usando llama.cpp; encaja en portatiles con GPU integrada o en servidores de bajo coste.
- Prototipado de chatbots conversacionales: el tag `conversational` y la plantilla Jinja permiten levantar rapidamente un asistente de chat mediante `llama-cli -hf kurkuriyowu/TLM1.3 --jinja` o `llama-server` para pruebas internas.
- Integracion en pipelines de desarrollo con endpoints: al estar marcado como `endpoints_compatible`, puede exponerse como API HTTP local en proyectos donde se quiera validar un flujo de chat sin depender de servicios en la nube.
- Experimentacion academica con cuantizacion agresiva: sirve como caso de estudio para medir la degradacion de un modelo ~2,6B convertido a Q2_K_L con Unsloth frente al modelo original.
- Despliegue en dispositivos edge: el bajo peso del fichero permite embeber el modelo en entornos sin GPU dedicada, por ejemplo Raspberry Pi con suficiente RAM, para tareas de generacion de texto de baja latencia.
- Base para fine-tuning ligero o evaluacion comparativa: al ser un Gemma 2 2B en GGUF, puede utilizarse como referencia en estudios sobre calidad percibida de modelos cuantizados en tareas de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB solo para pesos en Q2_K_L, mas overhead de contexto y KV cache; en practica se recomienda contar con 2-3 GB de memoria libre para contextos cortos.
- GPU recomendadas: al tratarse de una cuantizacion Q2, funciona en GPUs consumer modestas (GTX 1060 6GB, RTX 2060, RTX 3050, RTX 4090); tambien en CPU (AVX2 recomendado por llama.cpp).
- Cabe en GPU consumer: si, cualquier GPU con 4 GB o mas de VRAM puede ejecutarlo con comodidad; tambien en Apple Silicon unificado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), derivados como Ollama, y cualquier runtime compatible con GGUF; la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles; el Q2_K_L reduce memoria pero tipicamente penaliza velocidad por el descompresor de cuantizacion, sin cifras publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kurkuriyowu/TLM1.3 (esta build) | 2.614.341.888 | no disponible | no disponible | GGUF Q2_K_L | Repo Hugging Face, 0 descargas, 0 likes |
| Gemma 2 2B IT (original de Google, como referencia de la familia) | ~2,6B | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible en esta ficha |
| Otros GGUF de Gemma 2 2B (por ejemplo, conversiones comunitarias) | ~2,6B | no disponible | depende del autor | GGUF (varias cuantizaciones) | no disponible en esta ficha |

No se dispone de datos verificados en la informacion proporcionada para construir una comparativa numerica con rendimiento y licencia de alternativas; la tabla anterior solo refleja lo que aparece en el repositorio.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia, por lo que no puede asumirse permiso de uso comercial; el modelo derivado podria heredar restricciones del base, pero no consta en la ficha.
- Model card minima: no hay informacion sobre datos de entrenamiento, idiomas, contexto ni evaluacion, lo que impide auditar sesgos o calidad.
- Riesgo de alucinacion: no hay evaluaciones publicadas que acoten la fiabilidad; el uso en produccion sin validacion externa es arriesgado.
- Cuantizacion Q2_K_L: es una compresion muy agresiva que normalmente degrada la coherencia y el razonamiento respecto al modelo sin cuantizar; no hay comparativas de calidad en la ficha.
- Repositorio sin uso ni validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en la configuracion de cuantizacion.
- Posible confusion por el tag `gemma2`: aunque el repo se marca como familia Gemma 2, no consta confirmacion del autor sobre la procedencia exacta del checkpoint base ni sobre la correspondencia con `gemma-2-2b-it`.
- El comando de ejemplo con `--jinja` asume compatibilidad de plantilla Jinja; en versiones antiguas de llama.cpp puede fallar y requerir parametros de chat alternativos.
- Etiquetas think: no se mencionan en la informacion disponible, por lo que se desconoce si el modelo soporta modos de razonamiento explicito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurkuriyowu/TLM1.3
- Fichero de pesos: `gemma-2-2b-it.Q2_K_L.gguf` en el repositorio anterior
- Unsloth (herramienta de conversion citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime citado implicito en los comandos): no disponible en la informacion proporcionada
- Demos, papers y blogs adicionales: no disponible
