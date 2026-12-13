# mradermacher/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-35B-A3B-Instruct es un modelo de lenguaje conversacional de arquitectura Mixture of Experts (MoE) con 35B de parametros totales y aproximadamente 3B de parametros activos por token, segun indica su nombre. La version aqui descrita es una cuantizacion estatica en formato GGUF producida por mradermacher a partir del modelo original publicado por el usuario edgeinfinity en Hugging Face. El modelo esta disenado para tareas de instruccion y conversacion, con soporte de plantillas de chat.

La relevancia de esta ficha radica en que se trata de una publicacion de muy reciente creacion (diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta, y de la que no se dispone de model card tecnica detallada, benchmarks ni documentacion sobre el dataset de entrenamiento. El repositorio GGUF incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS) que permiten desplegar el modelo en distintos niveles de hardware.

Conviene advertir que el dato de parametros totales reportado en los safetensors del modelo original (56.376.690.560, es decir, unos 56,4B) no coincide con el "35B" que figura en el nombre del modelo. Esta discrepancia debe tenerse en cuenta al planificar el despliegue, ya que afecta directamente a los requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer; detalles no disponibles |
| Parametros totales | 56.376.690.560 segun safetensors del modelo original (el nombre indica 35B) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original en safetensors |
| Tamano del repositorio | 231,7 GB |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mixture of Experts con 35B de parametros totales y 3B activos, si bien el recuento de parametros de los safetensors del modelo base asciende a 56,4B, lo que sugiere que el total real es mayor que el indicado en el nombre o que el recuento incluye componentes adicionales. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension oculta.

Tampoco hay datos publicados sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.). La model card del repositorio GGUF es puramente tecnica y se limita a listar las cuantizaciones generadas y a referenciar el modelo original.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a instrucciones.
- Razonamiento y respuesta a instrucciones: por su denominacion "Instruct", se asume ajuste para seguir instrucciones, aunque no hay documentacion que lo detalle.
- Soporte de plantillas de chat: el repositorio incluye ficheros de configuracion de chat propios del formato GGUF.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 32-48 GB de VRAM o con offloading parcial a RAM, gracias a la reduccion de precision.
- Prototipado de asistentes conversacionales: al estar disponible en GGUF y con plantilla de chat, puede integrarse rapidamente en aplicaciones de chat multi-turno para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que facilita estudios de degradacion de calidad frente a tamano en pipelines de investigacion.
- Generacion de texto en entornos sin conectividad: al ser un modelo de pesos abiertos en formato GGUF, puede ejecutarse en local sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Servicio de inferencia con vLLM o TGI: partiendo del modelo original en safetensors, puede desplegarse en servidores con GPU profesional para atender cargas conversacionales con la ventaja de eficiencia de un MoE de pocos parametros activos.
- Experimentacion academica con arquitecturas MoE: sirve como base para estudiar el comportamiento de modelos con enrutamiento disperso en tareas de instruccion, aunque la falta de documentacion limita la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sobre ~56,4B parametros totales, aunque solo ~3B activos):
  - F16: ~113 GB.
  - Q8_0: ~60 GB.
  - Q6_K: ~46 GB.
  - Q5_K_M: ~39 GB.
  - Q4_K_M: ~33 GB.
  - Q3_K_M: ~26 GB.
  - Q2_K: ~19 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) solo para cuantizaciones muy bajas (Q2_K, Q3_K_S) o con offloading parcial a RAM del sistema.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q2_K a Q3_K_M, y en equipos con 32-64 GB de RAM mediante llama.cpp con offloading de capas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo original en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma familia ni de resultados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 35B pero los safetensors reportan 56,4B; verificar el tamano real antes de dimensionar el hardware.
- Ausencia de model card tecnica: no hay informacion sobre dataset, licencia, idiomas ni evaluaciones, lo que impide garantizar su idoneidad para produccion.
- Licencia no disponible: no puede confirmarse el uso comercial; contactar con el autor original antes de desplegar en entornos productivos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no puede acotarse su fiabilidad.
- Idiomas no declarados: no se puede asumir un rendimiento correcto en castellano ni en otros idiomas distintos del ingles.
- Sesgos: no documentados; se recomienda auditoria previa en aplicaciones sensibles.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento.
- Cuantizaciones muy agresivas (Q2_K, IQ4_XS): pueden degradar notablemente la calidad; validar con evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF
- Modelo original: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct
