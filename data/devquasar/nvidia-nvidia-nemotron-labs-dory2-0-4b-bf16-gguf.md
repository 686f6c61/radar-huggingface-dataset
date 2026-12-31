# DevQuasar/nvidia.NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.116.202.816 parámetros (aproximadamente 4,1 mil millones) desarrollado por NVIDIA dentro de su línea Nemotron Labs. Esta ficha cubre la versión cuantizada en GGUF que ha publicado el usuario DevQuasar a partir del checkpoint original `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, pensada para ejecutar el modelo en entornos locales y en hardware con memoria limitada.

El modelo resuelve el problema de la inferencia local de un LLM de escala 4B manteniendo las capacidades conversacionales del checkpoint original en formato BF16. Su relevancia inmediata radica en que la arquitectura Dory 2.0 introduce un parámetro de bucle (`dory2.num_loops`, con valor por defecto 4), lo que implica un patrón recurrente que todavía no está soportado en la rama principal de llama.cpp.

La información pública disponible es escasa: el repositorio GGUF no indica licencia, idiomas ni datos de entrenamiento, y la model card de esta versión se limita a documentar el proceso de cuantización y las instrucciones de compilación del fork de llama.cpp necesario para cargar la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona soporte de GDN rectangular y un bucle `dory2.num_loops` con valor por defecto 4) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio publica ficheros cuantizados; no se detallan los niveles concretos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (derivado del checkpoint BF16 original) |

## Arquitectura y entrenamiento

La arquitectura exacta de Dory 2.0 no se detalla en la información proporcionada. La model card de la versión GGUF sí aporta dos pistas técnicas concretas: el soporte en llama.cpp depende del trabajo sobre "rectangular GDN" (pr [#32765](https://github.com/ggml-org/llama.cpp/pull/32765)) y el modelo expone un parámetro de número de bucles (`dory2.num_loops`, por defecto 4) que puede sobrescribirse vía `--override-kv`. Esto sugiere una arquitectura con atención lineal de tipo Gated DeltaNet (GDN) y un mecanismo de recurrencia por capas o por bloques, aunque no se confirma en la documentación disponible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Los pesos originales se distribuyen en BF16 y esta versión GGUF es una cuantización de esos pesos; el proceso de cuantización se realizó con el commit `98738892f` del fork `shan18/llama.cpp`, rama `nemotron-academia`.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational` y `text-generation`).
- Compatible con endpoints (`endpoints_compatible` según los tags del Hub).
- Capacidad de razonamiento y código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no se declaran).
- Capacidades especiales: no disponible; el checkpoint está pensado para ser ejecutado con el fork de llama.cpp indicado.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo en GGUF puede cargarse con `llama-cli` o `llama-server` del fork `shan18/llama.cpp` (rama `nemotron-academia`), lo que permite ejecutar un LLM de 4B en máquinas sin acceso a la nube.
- Prototipado de aplicaciones conversacionales: con 4,1 mil millones de parámetros y cuantización, cabe en GPUs de consumo y sirve para desarrollar y probar chatbots antes de escalar a modelos mayores.
- Despliegue self-hosted con API compatible: al usar `llama-server`, se expone una API HTTP que puede integrarse en aplicaciones internas que requieran generación de texto sin depender de servicios externos.
- Experimentación con arquitecturas GDN y recurrentes: investigadores interesados en arquitecturas lineales de atención pueden estudiar el comportamiento del modelo variando `dory2.num_loops` (por ejemplo, con `--override-kv dory2.num_loops=int:2`) para analizar el efecto del número de bucles en calidad y latencia.
- Evaluación de cuantizaciones GGUF: el repositorio permite comparar la calidad de la versión cuantizada frente al BF16 original en tareas concretas del propio flujo de trabajo.
- Integración en pipelines de generación de texto sin GPU dedicada: al ser un GGUF de 4B, puede ejecutarse en CPU con el build de llama.cpp correspondiente, útil para entornos de pruebas o servidores sin aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no se indica en la información proporcionada. Como referencia general para un modelo de 4,1B en GGUF, las cuantizaciones de 4 bits suelen situarse en el entorno de 2,5-3 GB de pesos, pero este dato no está confirmado en la ficha.
- GPU recomendadas: no disponibles. El repositorio no especifica hardware objetivo.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño del modelo, es razonable esperar que sea ejecutable en GPUs de consumo, pero no está documentado.
- Opciones de despliegue: exclusivamente mediante el fork `shan18/llama.cpp`, rama `nemotron-academia` (commit `98738892f`), con soporte de compilación con `-DGGML_CUDA=ON`. La rama principal de llama.cpp no soporta todavía esta arquitectura.
- Latencia y throughput: no disponibles.

Nota importante de despliegue: un build estándar de llama.cpp no cargará estos ficheros; es obligatorio compilar el fork indicado. El número de bucles por defecto es 4 y puede sobrescribirse con `--override-kv dory2.num_loops=int:N`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio: no se puede asumir uso comercial sin consultar la licencia del checkpoint original `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`.
- Los idiomas soportados no se especifican, por lo que el comportamiento multilingüe es desconocido.
- La arquitectura Dory 2.0 no está soportada en la rama principal de llama.cpp; es necesario usar el fork `shan18/llama.cpp` (rama `nemotron-academia`) y el PR #32766 no está fusionado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de la calidad de la cuantización.
- No se han publicado benchmarks, por lo que no hay evidencia objetiva de rendimiento frente al checkpoint original ni frente a alternativas.
- Riesgo de alucinación y sesgos: no se documenta en la información disponible; al tratarse de un modelo de 4B, es esperable un riesgo superior al de modelos de mayor escala, aunque no hay datos que lo confirmen.
- El parámetro de bucles (`dory2.num_loops`) afecta al comportamiento del modelo y tiene un valor por defecto de 4; cambiar este valor puede alterar la calidad de las generaciones.
- Al ser un modelo derivado de otro checkpoint, las limitaciones del modelo original (contexto, idiomas, alineación) se heredan, pero no están documentadas aquí.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DevQuasar/nvidia.NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Fork de llama.cpp con soporte Dory 2.0: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- PR de llama.cpp para Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- PR de llama.cpp para GDN rectangular: https://github.com/ggml-org/llama.cpp/pull/32765
- Web del cuantizador: https://devquasar.com
- Página de apoyo del cuantizador: https://ko-fi.com/L4L416YX7C
