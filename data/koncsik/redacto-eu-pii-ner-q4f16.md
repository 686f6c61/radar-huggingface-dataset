# koncsik/redacto-eu-pii-ner-q4f16

## Resumen

Redacto Local AI model (q4f16 ONNX) es una version cuantizada y convertida a ONNX del modelo de clasificacion de tokens `bardsai/eu-pii-anonimization-multilang`, orientada a la deteccion y anonimizacion de informacion personal identificable (PII) en textos multilingues. Lo publica el autor `koncsik` como artefacto de distribucion para la extension de navegador y los plugins de IDE del proyecto Redacto (Chrome, Edge, Firefox, VS Code, JetBrains y Visual Studio), que lo descargan en el primer uso en lugar de empaquetarlo.

El modelo base es un XLM-RoBERTa ajustado para token classification con etiquetas de tipo PII, lo que le permite reconocer entidades como nombres, direcciones, correos electronicos o identificadores en varias lenguas europeas. Esta version concreta aplica una conversion a ONNX en fp16 seguida de una cuantizacion de pesos de 4 bits (MatMulNBits, block size 32, simetrica), con formato de datos externos de ONNX, lo que reduce el repositorio a unos 0,3 GB y permite ejecucion local en el navegador mediante transformers.js.

Su relevancia practica es la privacidad: al ejecutarse en el cliente, el texto que se analiza no sale del dispositivo, algo critico para herramientas de redaccion de documentos sensibles. La licencia Apache-2.0 del modelo base se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) para token classification, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp16 y cuantizacion de pesos de 4 bits (MatMulNBits, block size 32, simetrica) |
| Idiomas soportados | no disponible (el modelo base se denomina "multilang") |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (external-data), distribuido para transformers.js |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa, un encoder transformer multilingue preentrenado con enmascarado de tokens sobre corpus multilingues, que el modelo base ajusto como clasificador de tokens para etiquetado de PII. La tarea es de tipo token-classification: cada token recibe una etiqueta BIO (o similar) que indica si pertenece a una entidad sensible y de que tipo.

Esta publicacion no entrena el modelo: parte de `bardsai/eu-pii-anonimization-multilang` (DOI 10.57967/hf/8721) y aplica una cadena de conversion a ONNX en fp16 y posterior cuantizacion de pesos de 4 bits con MatMulNBits. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, algo poco habitual en un modelo de etiquetado. El repositorio incluye un manifiesto `redacto-model.json` con tamano y SHA-256 de cada fichero, que el cliente verifica tras la descarga.

## Capacidades

- Deteccion de informacion personal identificable (PII) a nivel de token en texto.
- Etiquetado multilingue, heredado del modelo base multilingue.
- Ejecucion local en navegador y en plugins de IDE mediante transformers.js y ONNX Runtime Web.
- Integracion en flujos de redaccion y anonimizacion de documentos antes de enviarlos o almacenarlos.
- Verificacion de integridad de los ficheros descargados mediante el manifiesto con hashes SHA-256.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificacion.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Redaccion de documentos en el navegador: la extension intercepta el texto antes de enviarlo a un servicio externo y sustituye las entidades PII detectadas, de modo que el contenido sensible no abandona el dispositivo.
- Cumplimiento de RGPD en formularios y aplicaciones web: el modelo puede marcar campos con datos personales en tiempo real para que la aplicacion aplique enmascarado o bloquee el envio.
- Anonimizacion previa a logs y telemetria: integrado en un pipeline de cliente, permite limpiar correos, telefonos y nombres antes de que los registros se transmitan a un servidor central.
- Revision de codigo en el IDE: los plugins de VS Code, JetBrains y Visual Studio pueden senalar cadenas con credenciales o datos personales en el codigo antes de un commit.
- Procesamiento de correos y tickets de soporte: el modelo etiqueta entidades en conversaciones multilingues para que el sistema las oculte en vistas compartidas o en exportaciones.
- Prototipado rapido en el navegador: al ser un artefacto ONNX pequeno (0,3 GB) y con transformers.js, se puede probar la deteccion de PII sin infraestructura de servidor.
- Distribucion ligera de software: los paquetes de Redacto no incluyen los pesos y los descargan bajo demanda, lo que simplifica el empaquetado y las actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,3 GB y la cuantizacion de 4 bits reduce la huella de pesos, por lo que la memoria necesaria es del orden de cientos de MB.
- GPU recomendadas: no aplica de forma estricta; el diseno apunta a CPU y a aceleracion WebGPU/WebAssembly en el navegador.
- Cabe en GPU de consumo: si, cualquier GPU con al menos unos pocos GB de memoria libre puede ejecutarlo, aunque el objetivo principal es la ejecucion en cliente.
- Opciones de despliegue: transformers.js (principal), ONNX Runtime (Web, Node o nativo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koncsik/redacto-eu-pii-ner-q4f16 | no disponible | no disponible | Token classification PII en ONNX 4 bits | Apache-2.0 | Hugging Face, transformers.js |
| bardsai/eu-pii-anonimization-multilang | no disponible | no disponible | Token classification PII (modelo base) | Apache-2.0 | Hugging Face |
| Modelos NER genericos tipo XLM-R base | no disponible | no disponible | Token classification general | variable | Hugging Face |

La comparativa se limita al modelo base y a alternativas genericas de la misma familia; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Al ser una cuantizacion de 4 bits, puede perder precision frente al modelo base en entidades poco frecuentes o en textos con ruido; no se documenta la degradacion exacta.
- Es un modelo de etiquetado, no generativo: no redacta ni reescribe texto, solo marca tokens.
- No se especifican los idiomas cubiertos ni el contexto maximo; conviene validar el comportamiento en el idioma y dominio concretos antes de produccion.
- Riesgo de falsos negativos y falsos positivos inherente a la deteccion de PII; no debe usarse como unico control de cumplimiento sin revision humana.
- Los sesgos del modelo base (XLM-RoBERTa ajustado) no se documentan en esta publicacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `THIRD_PARTY_NOTICES.md` del repositorio Redacto por si hay avisos adicionales.
- Los ficheros no son los originales del modelo base; cualquier auditoria debe partir del manifiesto con hashes incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koncsik/redacto-eu-pii-ner-q4f16
- Modelo base: https://huggingface.co/bardsai/eu-pii-anonimization-multilang
- Repositorio Redacto: https://github.com/HunKonTech/Redacto
- DOI del modelo base: 10.57967/hf/8721
