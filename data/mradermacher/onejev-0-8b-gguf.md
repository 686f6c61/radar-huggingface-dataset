# mradermacher/OneJev-0.8B-GGUF

## Resumen

OneJev-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo OneJev-0.8B, desarrollado originalmente por OmniJev y convertido a GGUF por mradermacher. Se trata de un modelo compacto de aproximadamente 1.000 millones de parámetros (1.006.672.704 según los pesos en safetensors) orientado a la toma de decisiones calibrada y a la actuación como agente sobre interfaces gráficas (GUI agents) y vídeo. La model card lo etiqueta explícitamente como "decision-model" y "system-one", lo que sugiere un enfoque en respuestas rápidas de tipo sistema 1 más que en razonamiento deliberativo extenso.

El modelo es multimodal: el repositorio incluye ficheros mmproj (proyección multimodal) en Q8_0 y f16 que acompañan a los pesos principales, lo que habilita el procesamiento de entradas visuales junto al texto. Está entrenado sobre el dataset OmniJev/OneJev-Data y declara soporte únicamente para inglés. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales significativas.

Su relevancia práctica radica en el tamaño: con cuantizaciones que van desde 0,6 GB (Q2_K) hasta 1,2 GB (Q8_0), puede ejecutarse en hardware de consumo y en entornos con recursos limitados, lo que lo hace atractivo para desplegar agentes de decisión o componentes de calibración dentro de pipelines más grandes sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal; detalles no publicados en la informacion disponible) |
| Parametros totales | 1.006.672.704 (aprox. 1,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base OmniJev/OneJev-0.8B mas alla de su caracter multimodal y su orientacion a decision y calibracion. Los tags de la model card indican "multimodal", "gui-agent", "video", "decision-model" y "calibration", lo que apunta a un transformer con proyeccion visual (mmproj) entrenado para tareas de percepcion de pantalla y video, y para emitir decisiones calibradas (probablemente con puntuaciones de confianza asociadas). El termino "system-one" sugiere un diseño orientado a respuestas rapidas e intuitivas, en contraposicion a cadenas de razonamiento largas.

El entrenamiento se realizo sobre el dataset OmniJev/OneJev-Data, cuyo contenido, numero de tokens y composicion no se especifican en la informacion proporcionada. Tampoco se documenta si hubo fases de RLHF, DPO u otras tecnicas de alineacion. La version aqui descrita es una cuantizacion estatica (quantize_version 2, salida con tensor quantised) realizada por mradermacher; el autor indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal de imagenes y video mediante el fichero mmproj (capturas de pantalla, fotogramas).
- Actuacion como agente sobre interfaces graficas (GUI agent): interpretacion de pantallas y toma de decisiones de accion.
- Modelo de decision con calibracion: orientado a emitir juicios o elecciones acompanados de estimaciones de confianza.
- Enfoque "system-one": respuestas rapidas de baja deliberacion, adecuado para bucles de decision de alta frecuencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no documentado en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede actuar como agente que observa capturas de pantalla y decide el siguiente clic o entrada, integrandose en frameworks de testing end-to-end para detectar regresiones de UI.
- Asistencia a usuarios en escritorio: un componente ligero que interpreta la pantalla del usuario y sugiere o ejecuta acciones guiadas, con la ventaja de caber en GPUs de consumo y responder con baja latencia.
- Filtrado y triaje de video: al aceptar entrada de video, puede clasificar fotogramas o segmentos y emitir decisiones calibradas (por ejemplo, si un evento merece revision humana), util en monitorizacion.
- Componente de calibracion en pipelines mayores: su orientacion a "decision-model" permite usarlo como cabeza de decision o verificador sobre las salidas de un modelo mayor, aprovechando su bajo coste de inferencia.
- Despliegue en edge o entornos con recursos limitados: con cuantizaciones de 0,6 a 1,2 GB puede ejecutarse en dispositivos con poca VRAM o incluso en CPU mediante llama.cpp, habilitando agentes locales sin conexion.
- Prototipado rapido de agentes GUI: investigadores pueden iterar sobre politicas de accion con un modelo pequeno antes de escalar a modelos mayores, reduciendo coste computacional por experimento.
- Analisis de capturas en herramientas de soporte: dado un screenshot de una aplicacion, el modelo puede describir el estado y proponer el siguiente paso al operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB con Q2_K a Q4_K_M; 0,9-1,2 GB con Q5_K_M a Q8_0; 2,1 GB con f16. Anadir 0,2-0,3 GB si se usa el mmproj multimodal.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen de sobra. En datacenter, A100 o H100 resultan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo e incluso en iGPU con memoria unificada; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio), asi como servidores compatibles con GGUF. El modelo base en safetensors puede servirse con transformers y, potencialmente, con vLLM o TGI si el modelo base es compatible (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia muy rapida en GPU consumer, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas de tamano similar, marcando los datos no verificados:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-0.8B (este) | ~1,0 B | no disponible | Si (mmproj) | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-0.5B / 1.5B | 0,5 B / 1,5 B | 32 K (familia Qwen2.5) | No | Apache 2.0 | Amplia |
| Llama 3.2 1B | 1,2 B | 128 K | No (la variante 11B es multimodal) | Llama 3.2 Community License | Amplia |
| SmolVLM-500M / 256M | 0,5 B / 0,25 B | no disponible | Si | Apache 2.0 | Amplia |

La comparacion de rendimiento con estos modelos no puede establecerse con los datos disponibles; se recomienda evaluar en la tarea concreta antes de adoptar el modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano u otros idiomas.
- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre un dataset no descrito, el riesgo de sesgos no evaluados es real.
- Riesgo de alucinacion inherente a modelos generativos de este tamano, especialmente en tareas de decision donde una salida erronea puede desencadenar acciones incorrectas en un agente GUI.
- La calibracion declarada no viene acompanada de metricas publicas (ECE, Brier, etc.) en la informacion disponible; conviene validarla empiricamente antes de confiar en las puntuaciones de confianza.
- No se especifica la longitud de contexto, lo que impide planificar tareas con historiales largos o video de muchos fotogramas.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- El autor de la cuantizacion advierte que no hay versiones con imatrix/weighted disponibles, lo que puede afectar a la calidad frente a cuantizaciones optimizadas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el dataset de entrenamiento deben verificarse por separado para confirmar que no imponen restricciones adicionales.
- Para agentes que ejecutan acciones reales, es imprescindible anadir capas de validacion y supervision humana; un modelo de 1 B no debe operar sin salvaguardas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev-0.8B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OneJev-0.8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
