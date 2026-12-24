# mradermacher/Jugurtha-2-9B-GGUF

## Resumen
Jugurtha-2-9B-GGUF es la version cuantizada en formato GGUF del modelo Jugurtha-2-9B, desarrollado por agbalu y empaquetado por mradermacher. Se trata de un modelo de lenguaje causal de aproximadamente 9.200 millones de parametros, ajustado para instrucciones y razonamiento, orientado a la lengua yabilita (kabyle, `kab`), una lengua bereber de Marruecos y Argelia con recursos digitales limitados, junto con ingles y frances.

El paquete incluye cuantizaciones estaticas en multiples niveles (de Q2_K a f16, ademas de IQ4_XS) y suplementos multimodales `mmproj`, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama. El modelo se presenta bajo el paraguas de "soberania IA" y se centra en lenguas de bajos recursos, una categoria habitualmente desatendida por los grandes modelos comerciales.

Su relevancia actual radica en que permite ejecutar un modelo de 9B con soporte especifico para kabyle en hardware de consumo, gracias a archivos que van desde 4,0 GB (Q2_K) hasta 18,5 GB (f16), y en que su licencia comunitaria y su enfoque en razonamiento con etiquetas think lo hacen susceptible de uso en investigacion linguistica y aplicaciones de traduccion o asistencia en bereber.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base `agbalu/Jugurtha-2-9B`; detalles concretos no disponibles) |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj Q8_0 y f16 |
| Idiomas soportados | Kabyle/taqbaylit (`kab`), ingles (`en`), frances (`fr`) |
| Licencia | agbalu-community-model-1.0 (enlace a LICENSE-MODEL en el repo base) |
| Formato de pesos | GGUF (safetensors en el repo base `agbalu/Jugurtha-2-9B`) |

## Arquitectura y entrenamiento
La model card del repositorio cuantizado no describe la arquitectura interna del modelo base, mas alla de clasificarlo como modelo causal de lenguaje ajustado a instrucciones con etiquetas think para razonamiento y como modelo "soberano" orientado a lenguas de bajos recursos. El recuento de parametros de los metadatos del Hub es de 9.197.093.888, coherente con un transformer denso de clase 9B; los detalles sobre tipo de atencion, capas, dimensiones de embeddings o estrategia de contexto no estan disponibles en la informacion proporcionada.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Los tags del modelo indican ajuste a instrucciones ("instruction-tuned"), razonamiento ("reasoning", "thinking") y caracter conversacional, lo que sugiere un pipeline de post-entrenamiento orientado a dialogos, pero no se especifica ningun detalle tecnico adicional.

## Capacidades
- Generacion de texto autoregresiva en kabyle, ingles y frances, con orientacion a instrucciones y dialogo multi-turno.
- Razonamiento explicito mediante etiquetas think, segun la documentacion y los tags del modelo.
- Modelo ajustado a instrucciones ("instruction-tuned"), apto para tareas de seguir instrucciones y conversacion.
- Soporte multimodal indicado por la presencia de archivos `mmproj` (Q8_0 y f16) en el repositorio cuantizado; la naturaleza concreta de las modalidades soportadas no se detalla.
- Capacidades multilingues restringidas a los tres idiomas declarados (kab, en, fr); el kabyle es el foco principal por ser lengua de bajos recursos.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes o generacion de codigo.

## Casos de uso
- Traduccion kabyle-ingles y kabyle-frances: el modelo esta entrenado especificamente para kabyle y pares adyacentes, por lo que puede emplearse en cuadros de traduccion ligera en aplicaciones moviles o sitios web, ejecutandose en CPU via GGUF.
- Asistencia en educacion bilingue en zonas berberofonas: sirve para generar explicaciones y ejercicios en kabyle partiendo de consignas en frances o ingles, con cuantizaciones Q4_K_M (5,9 GB) en equipos modestos.
- Documentacion linguistica y preservacion digital: generacion asistida de glosas, resumenes y transcripciones en kabyle a partir de textos aportados, sin depender de servicios en la nube.
- Chatbot comunitario o de atencion basica en kabyle: disponible para desplegar en una sola GPU de consumo con llama.cpp u Ollama, lo que permite asistencia conversacional sin conexion en contextos con conectividad limitada.
- Investigacion en procesamiento de lenguas de bajos recursos: banco de pruebas para estudiar el rendimiento de un 9B en kabyle, con cuantizaciones comparables y el modelo base en safetensors disponible para fine-tuning experimental.
- Generacion de contenido editorial multilingue kab-en-fr: util en medios locales o administraciones para primeiros borradores de notas de prensa o avisos comunitarios, con revision humana posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (modelo denso de 9,2B, segun cuantizacion): aproximadamente 4,5-5,5 GB para Q2_Q3; 6-7 GB para Q4_K_M; 7-8 GB para Q5 y Q6; 10-11 GB para Q8_0; 18-20 GB para f16.
- GPU recomendadas: A100 40GB, H100, L40S o A6000 para f16 y despliegues de mayor concurrencia; RTX 4090 (24 GB) para Q8_0 o f16 con margen; RTX 3080/4070 (10-16 GB) para Q4-Q8.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S/Q4_K_M (5,6-5,9 GB de archivo, mas overhead), y en 16 GB para Q8_0 o Q6_K.
- Opciones de despliegue: llama.cpp y Ollama/llama-server por el formato GGUF; tambien LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors usa transformers, con vLLM o TGI si el base lo soporta (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles; el repositorio anota las cuantizaciones Q4_K_S/Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", sin cifras.
- Suplemento multimodal: `mmproj` Q8_0 (0,7 GB) y f16 (1,0 GB) deben cargarse en paralelo al modelo si se quiere usar la parte multimodal, con su propio coste de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jugurtha-2-9B-GGUF | 9,2B | no disponible | agbalu-community-model-1.0 | Hugging Face (GGUF) |
| Otros modelos de bajos recursos en kabyle de tamano equivalente | no disponible | no disponible | no disponible | no disponible |
| Modelos genericos 9B (p. ej. familia abierta de 8-9B) | ~8-9B | 8k-128k (segun el modelo) | permisiva variable | Hugging Face |

No se dispone en la informacion de alternativas directamente comparables en kabyle con las que cotejar parametros, contexto y calidad. El punto diferencial comprobable de Jugurtha-2-9B-GGUF es su soporte nativo declarado de `kab` y la existencia de cuantizaciones GGUF optimizadas para hardware de consumo.

## Limitaciones y advertencias
- Sesgos: no documentados; al entrenarse sobre corpus limitados en kabyle, es esperable una cobertura desigual entre variantes dialectales y estandares no escritos, aunque la informacion no lo cuantifica.
- Riesgo de alucinacion: no se reportan medidas de mitigacion ni tasa de alucinacion; en lenguas de bajos recursos, la generacion de formas gramaticales inventadas es un riesgo conocido que conviene verificar con hablantes nativos.
- Contexto e idiomas: la longitud de contexto no se publica; el modelo declara solo kab, en y fr, por lo que su uso en otros idiomas no esta respaldado.
- Licencia: `agbalu-community-model-1.0` es una licencia no estandar con restricciones potenciales para uso comercial; hay que revisar el enlace LICENSE-MODEL antes de integrarlo en produccion.
- Caveat de produccion: el modelo base pesa ~18,5 GB en f16 para ~9,2B, lo que es coherente, pero el repositorio GGUF ocupa 85,1 GB porque incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Fidelidad de los archivos: las cuantizaciones muy bajas (Q2_K, Q3_K_S) pueden degradar notablemente el ya delicado rendimiento en kabyle; se recomienda Q4_K_M o superior.
- Etiquetas think: el modelo puede emitir etiquetas think durante la generacion; los clientes de produccion deben filtrarlas o desactivar el modo razonamiento si no se desea.
- No esta confirmado que el modelo base soporte despliegue eficiente en vLLM/TGI, ni se documentan capacidades de tool calling o funcionamiento como agente.

## Enlaces
- Hugging Face (cuantizado): https://huggingface.co/mradermacher/Jugurtha-2-9B-GGUF
- Modelo base: https://huggingface.co/agbalu/Jugurtha-2-9B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-2-9B/resolve/main/LICENSE-MODEL
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Jugurtha-2-9B-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Jugurtha-2-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa responsable de la cuantizacion: https://www.nethype.de/
