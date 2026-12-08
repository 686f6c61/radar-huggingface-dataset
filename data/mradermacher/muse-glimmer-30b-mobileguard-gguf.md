# mradermacher/Muse-Glimmer-30B-MobileGuard-GGUF

## Resumen

Muse-Glimmer-30B-MobileGuard es un modelo de lenguaje y vision (vision-language model) especializado en agentes moviles y grounding de interfaces graficas (GUI grounding), desarrollado por arthuryeti en el marco de la competicion White Circle Halo. El modelo parte de una base Glimmer de 30B (27.854.794.240 parametros reales en safetensors) y se afina mediante SFT y GRPO sobre el dataset muse-mobileguard-data, con un enfasis explicito en seguridad (safety) durante la interaccion con dispositivos moviles. La presente ficha documenta la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados.

El interes actual de esta publicacion radica en que combina tres lineas de trabajo candentes: modelos de 30B con capacidad multimodal, agentes que operan sobre interfaces de usuario reales y alineamiento orientado a seguridad en dominios de alto riesgo (acciones del agente sobre el dispositivo del usuario). La disponibilidad de cuantizaciones estaticas en GGUF (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB) mas los ficheros mmproj para el proyector multimodal facilita su despliegue con llama.cpp y Ollama.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No se dispone de informacion publica sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base arthuryeti/Muse-Glimmer-30B-MobileGuard es un vision-language model construido sobre una base Glimmer de 30B. La model card indica un pipeline de entrenamiento en dos fases: SFT (supervised fine-tuning) seguido de GRPO (Group Relative Policy Optimization, una variante de RL sin modelo critico separado). El dataset de ajuste es arthuryeti/muse-mobileguard-data, orientado a tareas de agente movil, grounding de GUI y seguridad. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni la arquitectura interna exacta (numero de capas, atencion, tipo de proyector visual).

La innovacion principal es la especializacion en grounding de interfaces moviles con un componente explicito de seguridad, entrenado mediante GRPO para optimizar recompensas relacionadas con acciones seguras. Los tags incluyen "halo" y "white-circle-halo-competition", lo que situa el modelo en el contexto de una competicion de agentes. La version documentada aqui es una conversion a GGUF realizada por mradermacher con cuantizaciones estaticas (no hay cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion). Se incluyen ficheros mmproj separados (Q8_0 de 2,2 GB y f16 de 3,9 GB) necesarios para la parte multimodal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Comprension de imagenes (vision-language model) para interpretar capturas de pantalla de interfaces moviles.
- GUI grounding: localizacion de elementos de interfaz a partir de instrucciones en lenguaje natural.
- Ejecucion de tareas de agente movil multi-paso (mobile-agent), incluyendo planificacion y acciones secuenciales.
- Enfasis en seguridad (safety) durante la interaccion con el dispositivo, alineado mediante GRPO.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones moviles: el modelo puede interpretar capturas de pantalla y generar acciones (toques, deslizamientos, entradas de texto) para recorrer flujos de UI de forma autonoma, reduciendo el mantenimiento de scripts de test fragiles.
- Asistentes de accesibilidad en dispositivos moviles: dado que el modelo hace grounding de elementos de interfaz y razona sobre acciones seguras, puede traducir instrucciones verbales en operaciones concretas para usuarios con dificultades motoras o visuales.
- Agentes de soporte tecnico guiado: un agente que observa la pantalla del usuario y le indica paso a paso como resolver un problema, validando el estado de la UI en cada paso.
- Automatizacion de tareas repetitivas en movil (RPA movil): rellenado de formularios, navegacion entre apps y extraccion de datos visibles en pantalla, con el componente de seguridad mitigando acciones destructivas.
- Investigacion en alineamiento y seguridad de agentes: el modelo sirve como banco de pruebas para evaluar como el GRPO con recompensas de seguridad afecta al comportamiento de un agente que opera sobre un dispositivo real.
- Evaluacion de interfaces y QA de UX: el modelo puede recorrer una app y reportar elementos no localizables, etiquetas ambiguas o flujos confusos, aprovechando su capacidad de grounding.
- Despliegue en entornos con GPU de consumo: gracias a las cuantizaciones Q4_K_S/Q4_K_M (16,2-17,0 GB), puede ejecutarse en una RTX 4090 de 24 GB para prototipado e iteracion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - Proyector multimodal adicional: mmproj-Q8_0 2,2 GB o mmproj-f16 3,9 GB
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) admite hasta Q6_K con margen ajustado; RTX 3090 (24 GB) similar; Q4_K_M cabe comodamente en 24 GB.
  - Profesional/datacenter: A100 40/80 GB, H100 80 GB para Q8_0 y contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4-Q6; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (el repo incluye el tag endpoints_compatible). Para el modelo base en safetensors, transformers; vLLM o TGI requeririan verificacion de soporte multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-MobileGuard (esta ficha) | ~27,9B | no disponible | si (vision) | Apache 2.0 | GGUF + safetensors |
| Modelos generalistas de ~30B (p. ej. familia Qwen/Llama de 30B) | ~30B | variable | segun variante | variable | amplia |
| Modelos especializados en GUI grounding de menor tamano | <10B tipicamente | variable | si | variable | amplia |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas concretas. La comparativa anterior es estructural; para una evaluacion de rendimiento seria necesario consultar resultados publicados del modelo base o de la competicion White Circle Halo.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un modelo afinado sobre un dataset especifico de agentes moviles, puede presentar sesgos de dominio y degradarse fuera de ese contexto.
- Alucinacion: como todo LLM, puede generar acciones o coordenadas de grounding incorrectas; en un agente movil esto puede traducirse en toques erroneos o flujos fallidos.
- Seguridad: aunque el modelo se entrena con GRPO orientado a safety, no se publican metricas de tasa de acciones inseguras; no debe desplegarse en produccion sobre dispositivos reales sin capas de validacion externas.
- Contexto: se desconoce la longitud de contexto, lo que impide planificar tareas de agente de muchos pasos con garantias.
- Cuantizaciones: las versiones Q2_K y Q3 presentan perdida de calidad notable; para uso serio se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos de la competicion White Circle Halo si el uso deriva de ella.
- Modelo base: esta ficha cubre la cuantizacion GGUF; para detalles de entrenamiento y evaluacion hay que consultar el repo del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-30B-MobileGuard-GGUF
- Modelo base: https://huggingface.co/arthuryeti/Muse-Glimmer-30B-MobileGuard
- Dataset de entrenamiento: https://huggingface.co/datasets/arthuryeti/muse-mobileguard-data
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-30B-MobileGuard-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
