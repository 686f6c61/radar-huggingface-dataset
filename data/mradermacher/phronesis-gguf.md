# mradermacher/Phronesis-GGUF

## Resumen

Phronesis es un modelo de lenguaje especializado en seguridad ofensiva y reconocimiento de redes, desarrollado originalmente por el usuario 34zY y distribuido en formato GGUF por mradermacher. Con 494 millones de parámetros, está afinado específicamente para generar y razonar sobre scripts NSE (Nmap Scripting Engine), tareas de reconocimiento y flujos de pentesting. Su reducido tamaño lo hace apto para ejecución en dispositivo (on-device) mediante llama.cpp, sin necesidad de infraestructura GPU dedicada.

El modelo parte de una base preentrenada y se ha especializado en un dominio muy concreto: la sintaxis y semántica de los scripts Nmap, el escaneo de redes y las tareas de reconocimiento asociadas al pentesting. Esto lo diferencia de los modelos generalistas, que suelen producir scripts NSE sintácticamente plausibles pero funcionalmente incorrectos. La ficha que nos ocupa corresponde a la versión cuantizada publicada por mradermacher, que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta f16).

La relevancia actual del modelo radica en su nicho: permite a analistas de seguridad y equipos de red generar plantillas de scripts NSE, interpretar resultados de escaneo y automatizar tareas de reconocimiento en local, sin enviar datos sensibles a APIs externas. Su licencia Apache 2.0 facilita la integración en herramientas comerciales y flujos internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica la variante exacta en la informacion disponible) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (34zY/Phronesis) en la documentacion proporcionada. Por el numero de parametros (494 millones) y la libreria declarada (transformers), se trata de un transformer de pequeno tamano, probablemente derivado de una familia tipo Qwen2.5-0.5B o similar, aunque esto no se confirma en la informacion disponible. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion realizado por mradermacher emplea cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Segun la model card, no se han generado cuantizaciones ponderadas con imatrix para este modelo en el momento de la publicacion. Los archivos GGUF resultantes oscilan entre 0,4 GB (Q2_K, Q3_K_S) y 1,1 GB (f16), lo que confirma que el modelo esta pensado para despliegue ligero en CPU o GPU de gama baja.

## Capacidades

- Generacion de scripts NSE (Nmap Scripting Engine) para tareas de reconocimiento y escaneo de red.
- Razonamiento sobre sintaxis y semantica de Nmap y sus modulos.
- Asistencia en flujos de pentesting y reconocimiento (recon).
- Generacion de texto conversacional en ingles dentro de su dominio de especializacion.
- Ejecucion on-device mediante llama.cpp, sin dependencia de APIs externas.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).

No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Generacion de plantillas de scripts NSE: el modelo puede producir esqueletos de scripts Nmap para tareas de descubrimiento de servicios, aprovechando su entrenamiento especifico en la sintaxis NSE y evitando los errores tipicos de modelos generalistas.
- Analisis de resultados de escaneo: dado un volcado de salida de Nmap, el modelo puede ayudar a interpretar servicios detectados y proponer siguientes pasos de enumeracion, todo en local para no exponer datos de red sensibles.
- Automatizacion de reconocimiento en entornos aislados: al ejecutarse on-device con llama.cpp, encaja en laboratorios de pentesting sin conectividad externa, donde enviar informacion a APIs en la nube no es viable.
- Formacion y laboratorios: util para generar ejemplos de scripts NSE y explicar su estructura a estudiantes de seguridad, con la ventaja de que el modelo cabe en cualquier portatil.
- Asistencia en pipelines de CI/CD de seguridad: integrable como generador de scripts de reconocimiento en flujos automatizados de evaluacion, gracias a su licencia Apache 2.0 y su reducido consumo de recursos.
- Prototipado rapido de herramientas internas: equipos de red pueden generar utilidades de escaneo personalizadas y validarlas manualmente antes de desplegarlas, reduciendo el tiempo de escritura de scripts repetitivos.
- Despliegue en dispositivos con recursos limitados: con cuantizaciones de 0,4-0,6 GB, puede ejecutarse en Raspberry Pi o contenedores ligeros para tareas de reconocimiento puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16); en la practica, menos de 2 GB incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060). Tambien viable en CPU pura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base en safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (494M parametros) se espera inferencia en tiempo real en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en NSE y pentesting en la documentacion proporcionada. Como referencia de categoria (modelos pequenos de ~500M parametros), podrian citarse Qwen2.5-0.5B o SmolLM2-360M, pero no se han publicado comparativas de rendimiento entre ellos y Phronesis en la informacion disponible, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- No se documentan datos sobre sesgos, pero al ser un modelo pequeno y especializado, es probable que tenga un conocimiento general limitado fuera del dominio de seguridad y redes.
- Riesgo de alucinacion en scripts NSE: aunque especializado, un modelo de 494M parametros puede generar funciones o modulos inexistentes; todo script generado debe revisarse y probarse antes de su uso.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas con entradas largas (por ejemplo, volcados extensos de Nmap).
- Uso dual: el modelo esta orientado a pentesting y reconocimiento; su uso debe limitarse a entornos autorizados. La licencia Apache 2.0 no impone restricciones de uso, pero la responsabilidad legal del uso ofensivo recae en el usuario.
- No se han publicado cuantizaciones ponderadas con imatrix; las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia de los scripts generados.
- El repositorio tiene 0 likes y un pipeline no definido, lo que sugiere una validacion comunitaria escasa; conviene tratar el modelo con cautela en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phronesis-GGUF
- Modelo base: https://huggingface.co/34zY/Phronesis
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Phronesis-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
