# mradermacher/MySky-9B-v2-i1-GGUF

## Resumen

MySky-9B-v2-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix del modelo MySky-9B-v2, publicado por el usuario mradermacher. El modelo original lo desarrolla syding9 y se presenta como un vision-language model orientado a computer use, agentes de interfaz grafica (GUI) y agentes de escritorio, con soporte de operacion full-duplex. El repositorio deriva del checkpoint base syding9/MySky-9B-v2 y las cuantizaciones se han generado con calibracion imatrix para reducir la perdida de calidad en niveles bajos de precision.

El modelo cuenta con aproximadamente 8.953 millones de parametros totales, segun los metadatos del Hub, y su repo GGUF ocupa 8,4 GB. La model card declara el ingles (en) como unico idioma soportado y etiqueta el modelo como conversacional y merged. No se publican en la informacion disponible datos de arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

Su relevancia actual radica en que facilita el despliegue local de un modelo multimodal de 9B especializado en automatizacion de escritorio y control de GUI, tareas donde la combinacion de percepcion visual y accion sobre la interfaz es critica. Las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, algo relevante para agentes autonomos que requieren inferencia en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (vision-language model; etiquetas merged y full-duplex) |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-Q2_K, i1-IQ3_M y otras variantes del conjunto de quants previsto (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion derivada); archivo imatrix incluido |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Las etiquetas indican que se trata de un vision-language model, por lo que el checkpoint combina un codificador visual con un modelo de lenguaje, aunque no se especifica el tipo de transformer, la integracion multimodal ni la dimension del codificador visual. Las etiquetas "merged" y "full-duplex" sugieren que el checkpoint base proviene de una fusion de pesos y que el modelo soporta interaccion bidireccional simultanea, pero no se detalla el procedimiento de fusion ni el mecanismo de full-duplex.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de datos de GUI, capturas de pantalla o trayectorias de agente), ni sobre si se aplicaron etapas de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o estrategias de compresion. El trabajo de cuantizacion de mradermacher emplea calibracion imatrix (fichero .imatrix.gguf de 0,1 GB incluido en el repo) para optimizar la asignacion de bits a lo largo de las capas.

## Capacidades

- Generacion de texto conversacional multirrol, segun la etiqueta conversational.
- Percepcion visual: el modelo es un vision-language model, por lo que acepta imagenes ademas de texto.
- Computer use y control de interfaz grafica: etiquetas gui-agent y desktop-agent.
- Uso como agente de escritorio en flujos de automatizacion.
- Interaccion full-duplex: segun la etiqueta, el modelo esta disenado para intercambio simultaneo de informacion.
- Capacidades multilingues: limitadas al ingles declarado; no se documenta soporte de castellano.
- Generacion de codigo, matematicas y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo, al ser un desktop-agent con percepcion visual, puede observar la pantalla y proponer o ejecutar acciones sobre ventanas y controles para flujos recurrentes (por ejemplo, rellenado de formularios o gestion de archivos).
- Agente de navegacion web asistida: utilizaria su capacidad de gui-agent para interpretar capturas de paginas y localizar elementos interactivos en tareas de extraccion o comprobacion de informacion.
- Soporte tecnico guiado por capturas: el usuario envia una imagen de su escritorio con un error y el modelo, gracias a su naturaleza vision-language, diagnostica el problema y sugiere pasos concretos.
- Asistentes de productividad locales: al estar cuantizado en GGUF, puede ejecutarse en una estacion de trabajo sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rapido de agentes GUI: investigadores que quieran validar politicas de actuacion sobre escritorio pueden usar las cuantizaciones i1-IQ3_M o i1-Q2_K en hardware limitado antes de pasar a un checkpoint de mayor precision.
- Experimentacion con interaccion full-duplex: la etiqueta full-duplex permite explorar aplicaciones de asistencia en tiempo real donde el modelo procesa entradas continuas, como demostraciones de agentes conversacionales con vision.
- Integracion en pipelines de evaluacion de agentes: el archivo imatrix y las distintas cuantizaciones permiten comparar el impacto de la precision en tareas de computer use dentro de un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB para i1-Q2_K y 4,6 GB para i1-IQ3_M, segun los tamanos de fichero publicados. El resto de variantes del conjunto previsto de quants no tiene tamanos detallados en la informacion disponible.
- GPU recomendadas: no disponibles de forma especifica; por el tamano de las cuantizaciones, caben en GPU de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090. Para el checkpoint original en bf16/fp16 (en torno a 18 GB solo de pesos) se requeriria una A100, H100 o una GPU de 24 GB como minimo.
- Cabe en consumer GPU: si, en las cuantizaciones i1-Q2_K e i1-IQ3_M; el resto de variantes deberia verificarse segun su tamano final.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (solo con soporte GGUF) y cualquier runtime compatible con GGUF. Los archivos mmproj para el componente visual estan en el repositorio estatico mradermacher/MySky-9B-v2-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no disponible.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion proporcionada, por lo que no se puede confirmar la viabilidad de uso comercial sin consultar el repositorio base syding9/MySky-9B-v2.
- El idioma declarado es unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- No se publican datos de longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones o trayectorias de agente largas.
- No hay benchmarks publicados: el rendimiento real en tareas de computer use, GUI o vision no puede verificarse con numeros.
- Las cuantizaciones de muy baja precision (i1-Q2_K, IQ2, IQ1) pueden degradar significativamente la calidad, especialmente en tareas que dependen de la percepcion visual.
- El modelo base es un checkpoint merged, lo que puede implicar artefactos de fusion no documentados.
- Riesgo de alucinacion no cuantificado; en tareas de control de escritorio, la ejecucion de acciones erroneas sobre el sistema del usuario supone un riesgo operativo que exige sandboxing y supervision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio GGUF con cuantizaciones imatrix: https://huggingface.co/mradermacher/MySky-9B-v2-i1-GGUF
- Repositorio con cuantizaciones estaticas y archivos mmproj: https://huggingface.co/mradermacher/MySky-9B-v2-GGUF
- Modelo base: https://huggingface.co/syding9/MySky-9B-v2
- Pagina de resumen y descargas: https://hf.tst.eu/model#MySky-9B-v2-i1-GGUF
- Guia de uso de ficheros GGUF multi-parte (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
