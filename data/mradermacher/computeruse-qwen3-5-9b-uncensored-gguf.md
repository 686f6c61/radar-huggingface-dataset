# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo ComputerUse-Qwen3.5-9B-Uncensored, publicado por el usuario mradermacher a partir del repositorio original de master-is-six. El modelo base parte de Qwen3.5, la familia de modelos de la empresa china Alibaba, y ha sido ajustado para tareas de "computer use", es decir, interaccion con interfaces graficas y entornos de escritorio mediante agentes, ademas de haber sido sometido a un proceso de "uncensoring" que elimina parte de las restricciones de seguridad del modelo original.

El repositorio contiene unicamente pesos cuantizados, no el modelo en precision completa. Con 8.953.803.264 parametros totales (aproximadamente 9 mil millones), se situa en la gama media de modelos densos, lo que permite su despliegue en GPUs de consumo con cuantizaciones agresivas. El tamano del repositorio (65,4 GB) se debe a que incluye multiples variantes de cuantizacion en un mismo espacio.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: no hay model card sustantiva, no se declaran licencia, idiomas ni resultados de benchmarks, y el modelo no registra descargas ni likes en el momento de la consulta. Se trata, por tanto, de un artefacto de nicho orientado a experimentacion con agentes de escritorio, no de un modelo con validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5), detalles no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el nombre y el linaje (Qwen3.5), se trata de un transformer denso de aproximadamente 9 mil millones de parametros, pero no se especifican en la informacion proporcionada el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la model card del repositorio cuantizado no aporta ningun dato: no se indica el volumen de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El sufijo "ComputerUse" sugiere un ajuste fino orientado a tareas de control de interfaz grafica (clic, escritura, lectura de pantalla), y el sufijo "Uncensored" indica que se ha aplicado alguna tecnica de ablacion o reentrenamiento para reducir los rechazos del modelo ante peticiones restringidas. Ninguno de estos procesos esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Capacidades de "computer use" inferidas del nombre del modelo base: interaccion con entornos de escritorio, lectura de capturas de pantalla y emision de acciones (clics, teclado, navegacion).
- Compatibilidad con endpoints, segun el tag "endpoints_compatible", lo que permite su despliegue mediante infraestructura de inferencia estandar.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: probable por su orientacion a computer use, pero no documentado.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede emplearse como agente que interpreta el estado de una interfaz y emite acciones de raton y teclado, adecuado por su ajuste especifico a computer use.
- Pruebas de regresion de interfaces graficas: integrado en pipelines de QA, el modelo puede recorrer flujos de usuario y detectar rupturas en la UI, siempre que se valide su fiabilidad con supervision humana.
- Asistencia a usuarios en entornos corporativos: conversaciones multi-turno para guiar a un usuario a traves de aplicaciones de escritorio, aprovechando su naturaleza conversacional.
- Prototipado rapido de agentes: al estar disponible en GGUF, permite levantar un agente local con llama.cpp u Ollama sin depender de APIs externas, util para experimentacion en laboratorio.
- Investigacion sobre alineacion y seguridad: la variante "Uncensored" es un objeto de estudio para analizar el comportamiento de modelos con restricciones reducidas, en entornos controlados y con fines de evaluacion.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo, habilitando demos locales de agentes de escritorio.
- Generacion de texto general: pese a su especializacion, el modelo conserva capacidades conversacionales para tareas de redaccion y resumen, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M, 7-8 GB con Q5_K_M, 9-10 GB con Q8_0 y unos 18 GB con x-f16 (estimaciones a partir del numero de parametros, no verificadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias; A100 o H100 para precision completa o despliegues concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 y Q5; las variantes Q2_K y Q3_K permiten bajar de 6 GB con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored-GGUF | ~8,95 B | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (version base) | Apache 2.0 (tipicamente) | safetensors y GGUF |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens | Llama 3.1 Community License | safetensors y GGUF |
| Mistral 7B Instruct | ~7,2 B | 32.000 tokens | Apache 2.0 | safetensors y GGUF |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que solo se contrastan parametros, contexto y licencia. Los datos de los modelos alternativos corresponden a sus versiones publicas conocidas y pueden variar.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card sustantiva, ni licencia declarada, ni idiomas, ni benchmarks, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no puede confirmarse el uso comercial; tratar como no apto para produccion hasta verificar los terminos del modelo base Qwen3.5 y del ajuste de master-is-six.
- Riesgo de alucinacion: inherente a los modelos de ~9 B, especialmente en tareas de computer use donde una accion erronea puede tener efectos reales en el sistema.
- La variante "Uncensored" elimina parte de las salvaguardas del modelo original, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros externos y supervision.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de pruebas independientes.
- Contexto desconocido: no puede planificarse su uso en tareas que requieran ventanas largas sin verificar el limite real.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano.
- Repositorio de 65,4 GB: la descarga completa incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Procedencia del ajuste fino no verificada: el autor del modelo base (master-is-six) no aporta documentacion en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- Familia Qwen (Alibaba): no disponible en la informacion proporcionada
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada
