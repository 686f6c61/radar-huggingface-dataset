# mradermacher/Colossus-2.2-i1-GGUF

## Resumen

Colossus-2.2-i1-GGUF es la versión cuantizada en formato GGUF del modelo KSTRLAI/Colossus-2.2, un modelo de lenguaje de 4.022 millones de parámetros (aproximadamente 4B) especializado en matemáticas, física, código, chat y razonamiento. La cuantización ha sido realizada por mradermacher, un conocido publicador de cuantizaciones GGUF que emplea calibración mediante imatrix para preservar la calidad en los niveles de compresión más agresivos.

El modelo base se distribuye bajo licencia Apache 2.0 y está orientado a tareas que requieren razonamiento estructurado, con especial énfasis en dominios científico-técnicos. El repositorio ofrece un espectro amplio de cuantizaciones, desde IQ1_S (1,2 GB) hasta Q6_K (3,4 GB), lo que permite desplegarlo en hardware muy diverso, desde equipos de gama baja hasta GPU de consumo con suficiente VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B parámetros especializado en dominios técnicos en hardware asequible, manteniendo la compatibilidad con el ecosistema llama.cpp y sus derivados (Ollama, LM Studio, etc.). El repositorio acumula 2.940 descargas y un tamaño total de 48 GB, lo que refleja el interés de la comunidad por variantes ligeras y ejecutables localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con calibracion imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base KSTRLAI/Colossus-2.2 más allá de que se trata de un transformer con 4.022 millones de parámetros. La model card del repositorio cuantizado no incluye datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Los tags del modelo (math, physics, code, chat, reasoning) sugieren un entrenamiento orientado a dominios técnicos y conversacionales, pero no se proporcionan detalles verificables sobre el proceso.

La innovación técnica destacable de este repositorio es el uso de cuantización con calibración imatrix (importance matrix), que ajusta los pesos cuantizados en función de la importancia de cada tensor para la perplejidad del modelo. Esto permite que las cuantizaciones de baja precisión (IQ2, IQ3) mantengan una calidad superior a las cuantizaciones estáticas equivalentes. El repositorio incluye el archivo imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, orientada a chat multi-turno.
- Razonamiento matemático y resolución de problemas cuantitativos.
- Razonamiento físico y dominio de conceptos científicos.
- Generación y análisis de código en el contexto de tareas técnicas.
- Razonamiento multi-paso (el tag "reasoning" sugiere capacidad de descomposición de problemas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de resolución de problemas matemáticos: el modelo puede emplearse para resolver ecuaciones, explicar demostraciones y verificar cálculos paso a paso, aprovechando su especialización declarada en matemáticas. Adecuado para entornos educativos y de autoaprendizaje donde se requiera ejecución local sin dependencia de API.

- Tutor de física para estudiantes: con su orientación a física, puede explicar conceptos, resolver problemas de mecánica, termodinámica o electromagnetismo y generar ejercicios prácticos. La cuantización Q4_K_M (2,6 GB) permite ejecutarlo en portátiles con GPU modesta.

- Generación de código en pipelines de desarrollo: el modelo puede integrarse en herramientas de autocompletado o revisión de código en inglés, aunque su tamaño de 4B limita la complejidad de las tareas frente a modelos mayores. Útil para snippets, funciones auxiliares y explicación de código existente.

- Chatbot técnico de soporte interno: desplegado con llama.cpp u Ollama, puede gestionar conversaciones multi-turno sobre temas de ingeniería, matemáticas y programación, con la ventaja de que los datos no salen de la infraestructura local.

- Prototipado rápido de aplicaciones de razonamiento: gracias a las múltiples cuantizaciones (desde 1,2 GB), los desarrolladores pueden probar el modelo en entornos con recursos limitados antes de escalar a versiones mayores o a la nube.

- Análisis y explicación de documentación científica: el modelo puede resumir y explicar textos técnicos en inglés, facilitando la comprensión de papers o manuales. La ventana de contexto es un factor limitante no especificado, por lo que conviene validar con documentos de extensión moderada.

- Experimentación educativa en aulas: al ser Apache 2.0 y ejecutable en hardware de consumo, es adecuado para talleres de IA donde los estudiantes aprendan a desplegar y evaluar modelos localmente sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - IQ1_S / IQ1_M: aproximadamente 1,2 GB de pesos; con overhead de contexto, unos 1,5-2 GB.
  - IQ2_XXS a IQ2_M: entre 1,3 y 1,6 GB de pesos; 2-2,5 GB con contexto.
  - Q3_K_S a Q3_K_L: entre 2,0 y 2,3 GB; 2,5-3 GB con contexto.
  - Q4_K_M (recomendada): 2,6 GB de pesos; 3-3,5 GB con contexto moderado.
  - Q5_K_M: 3,0 GB; 3,5-4 GB con contexto.
  - Q6_K: 3,4 GB; 4-4,5 GB con contexto.

- GPU recomendadas:
  - GPU de consumo con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q3-Q4.
  - GPU con 6-8 GB (RTX 3060, RTX 4060 Ti, RTX 2070) para Q4-Q6 con contexto amplio.
  - GPU de 8-16 GB (RTX 3080, RTX 4080, RTX 4090) para Q6_K con contexto largo y mayor throughput.
  - GPU profesionales (A100, H100) no son necesarias para este tamaño, pero pueden emplearse para servir múltiples instancias.

- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más, especialmente en cuantizaciones Q3 y Q4.

- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp, y cualquier runtime compatible con GGUF. También es posible usar vLLM o TGI si se convierte el modelo a safetensors, aunque el formato nativo es GGUF.

- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa para un modelo de 4B en Q4_K_M sobre una RTX 3060, cabría esperar decenas de tokens por segundo, pero este dato no está confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Colossus-2.2-i1-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | Especializado en math, physics, code, reasoning |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingüe con buen rendimiento en código y matemáticas |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista con contexto muy largo y soporte multilingüe |
| Phi-3.5-mini-instruct | 3,82B | 131.072 tokens | MIT | safetensors, GGUF | Enfoque en razonamiento y código, contexto largo |

La comparativa se basa en modelos de tamaño similar ampliamente conocidos; no se dispone de datos de rendimiento comparativo directo entre Colossus-2.2 y estas alternativas, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos presentes en el corpus, pero no hay confirmación oficial.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en dominios técnicos como matemáticas y física, las respuestas incorrectas pueden parecer plausibles, por lo que se recomienda verificación humana en entornos críticos.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar el rendimiento en conversaciones largas o documentos extensos. Se recomienda validar empíricamente antes de usarlo en producción con entradas largas.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se atribuya adecuadamente. No obstante, el modelo base podría tener condiciones adicionales no reflejadas en la model card del cuantizador; conviene revisar el repositorio original KSTRLAI/Colossus-2.2.
- Caveats para producción: las cuantizaciones de baja precisión (IQ1, IQ2) degradan notablemente la calidad; para uso en producción se recomienda Q4_K_M o superior. Además, el autor del modelo base no ha publicado benchmarks, por lo que el rendimiento real en tareas específicas debe evaluarse con un conjunto de validación propio.
- El repositorio tiene 0 likes y 2.940 descargas, lo que sugiere una adopción moderada; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face del modelo cuantizado: https://huggingface.co/mradermacher/Colossus-2.2-i1-GGUF
- Modelo base: https://huggingface.co/KSTRLAI/Colossus-2.2
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Colossus-2.2-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Colossus-2.2-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
