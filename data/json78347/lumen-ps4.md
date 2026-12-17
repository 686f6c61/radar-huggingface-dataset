# json78347/lumen-ps4

## Resumen

Lumen para PS4 es una aplicacion de chat con IA completamente offline disenada para consolas PlayStation 4 con jailbreak GoldHEN. El paquete, distribuido como archivo PKG de 10,5 GB, integra cuatro variantes de la familia Qwen3.5 (0.8B, 2B, 4B y 9B) que se ejecutan sobre la GPU de la propia consola, sin necesidad de conexion a internet una vez instalado. El proyecto es un fork de Garlic LLM y esta publicado por el usuario json78347 en Hugging Face.

La relevancia de este lanzamiento radica en que demuestra la viabilidad de ejecutar modelos de lenguaje de hasta 9B parametros en hardware de 2013 con recursos muy limitados (8 GB de memoria GDDR5 compartida entre CPU y GPU), algo posible gracias a tecnicas de cuantizacion agresiva y a un motor de inferencia optimizado. Ademas, incorpora busqueda web opcional con activacion automatica y chat de voz completo mediante los modelos Parakeet (reconocimiento de voz) y Chatterbox (sintesis de voz).

El repositorio tiene 79,8 GB, coherente con la inclusion de multiples variantes de pesos y modelos auxiliares de voz. No se dispone de informacion sobre el pipeline de inferencia ni sobre los idiomas soportados mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, base de los modelos) |
| Parametros totales | Cuatro variantes: 0.8B, 2B, 4B y 9B (segun modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card no detalla los formatos exactos usados en el PKG) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 (aplicacion Lumen); los modelos Qwen3.5 son Apache-2.0; Parakeet CC-BY-4.0; Chatterbox MIT |
| Formato de pesos | No disponible (empaquetados dentro de un PKG de 10,5 GB) |

## Arquitectura y entrenamiento

Lumen no es un modelo entrenado desde cero, sino una aplicacion de inferencia empaquetada para PS4 que integra los modelos Qwen3.5 de Alibaba en cuatro tamanos (0.8B, 2B, 4B y 9B). La arquitectura subyacente corresponde a la familia Qwen3.5, basada en transformers, aunque la model card no detalla configuraciones especificas como numero de capas, dimensiones ocultas o mecanismos de atencion.

El componente diferencial es el motor de GPU de Garlic LLM, heredado por fork, que permite ejecutar inferencia sobre el hardware grafico de la PS4. Los modelos de voz anaden dos componentes: Parakeet v3 de NVIDIA para transcripcion de voz a texto y Chatterbox de Resemble AI para sintesis de voz, con una voz "Airy" clonada de una grabacion de dominio publico de LibriVox. La version 1.21 introduce busqueda web con tres modos (Off, Auto, Always) que se activa automaticamente cuando la pregunta lo requiere. No se dispone de datos sobre el proceso de entrenamiento, fine-tuning, RLHF o DPO aplicado a los modelos subyacentes.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante los modelos Qwen3.5 integrados.
- Razonamiento y respuesta a preguntas generales, con cuatro tamanos seleccionables segun recursos disponibles.
- Chat de voz completo: reconocimiento de voz (Parakeet v3) y sintesis de voz (Chatterbox) con voz clonada.
- Busqueda web opcional con activacion automatica (modos Off, Auto y Always) en la version 1.21.
- Funcionamiento completamente offline tras la instalacion, sin dependencia de internet.
- Ejecucion local en la GPU de la PS4, sin servidores externos.
- Soporte de multiples modelos en un mismo paquete (0.8B, 2B, 4B y 9B).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en PS4: el usuario puede mantener conversaciones multi-turno con el modelo sin conexion a internet, util en entornos sin red o para preservar privacidad, ejecutandose integramente en la GPU de la consola.
- Chat por voz en la consola: gracias a la integracion de Parakeet y Chatterbox, se puede mantener una conversacion hablada natural, adecuada para uso en television o con mando, sin teclado.
- Consultas con busqueda web automatica: el modo Auto activa la busqueda cuando detecta que la pregunta requiere informacion actualizada, permitiendo responder sobre eventos recientes sin configuracion manual.
- Evaluacion de modelos Qwen3.5 en hardware restringido: investigadores pueden comparar el comportamiento de las variantes 0.8B, 2B, 4B y 9B en un entorno de recursos muy limitados (8 GB GDDR5 compartidos), obteniendo datos sobre degradacion por cuantizacion.
- Entretenimiento y compania en entorno domestico: la aplicacion ofrece un asistente de chat en la consola para uso recreativo, con la ventaja de no requerir suscripcion ni conexion.
- Demostracion de IA local en consolas: el proyecto sirve como referencia tecnica para portar motores de inferencia (Garlic LLM) a hardware de consola con jailbreak, documentando el proceso de empaquetado PKG y despliegue.
- Pruebas de robustez de modelos pequenos: la variante 0.8B permite experimentar con modelos de baja capacidad en un entorno controlado y sin coste de API, util para prototipado de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Consola objetivo: PlayStation 4, PS4 Slim y PS4 Pro con jailbreak GoldHEN, firmwares 9.00 a 14.00.
- Memoria: la PS4 dispone de 8 GB de GDDR5 compartida entre CPU y GPU; el modelo debe caber en ese presupuesto junto con el sistema operativo, lo que condiciona el tamano maximo utilizable (la variante 9B requiere cuantizacion agresiva).
- GPU: la GPU integrada de la PS4 (AMD GCN, 1,84 TFLOPS en PS4 base, 4,2 TFLOPS en PS4 Pro) ejecuta la inferencia mediante el motor de Garlic LLM.
- Almacenamiento: el paquete PKG ocupa 10,5 GB; se recomienda USB exFAT para transferencia (FAT32 no admite archivos de mas de 4 GB).
- Opciones de despliegue: instalacion directa en la consola mediante Direct Package Installer (URL) o GoldHEN Package Installer desde USB.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No es compatible con GPU de PC convencionales; el despliegue esta disenado especificamente para hardware PS4.

## Comparativa con modelos similares

| Aspecto | Lumen para PS4 | Garlic LLM | Qwen3.5 (original) |
|---|---|---|---|
| Proposito | App de chat offline para PS4 | Motor de inferencia LLM (base de Lumen) | Modelos de lenguaje de Alibaba |
| Modelos incluidos | Qwen3.5 0.8B, 2B, 4B, 9B | Qwen3.5 9B (segun la model card) | Familia Qwen3.5 completa |
| Plataforma | PS4 con GoldHEN | Multiples (motor GPU) | Servidores, PC, edge |
| Voz | Si (Parakeet + Chatterbox) | No documentado | No aplica |
| Busqueda web | Si (modo Auto/Always) | No documentado | No aplica |
| Licencia | GPL-3.0 (app); Apache-2.0 (modelos) | GPL-3.0 | Apache-2.0 |
| Disponibilidad | Hugging Face (PKG) y GitHub | GitHub | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una PS4 con jailbreak GoldHEN y firmware entre 9.00 y 14.00; no funciona en consolas sin modificar ni en otros firmwares.
- El rendimiento esta fuertemente limitado por los 8 GB de memoria compartida y la GPU de la consola; las variantes 4B y 9B probablemente operen con cuantizacion muy agresiva, con posible degradacion de calidad.
- No se documentan idiomas soportados; la cobertura multilingue depende de los modelos Qwen3.5 subyacentes y no esta verificada en la model card.
- La licencia GPL-3.0 de la aplicacion impone obligaciones de copyleft para redistribuciones o modificaciones; los modelos Qwen3.5 son Apache-2.0, Parakeet CC-BY-4.0 y Chatterbox MIT, por lo que hay que respetar cada licencia por separado.
- La voz "Airy" se clona de una grabacion de dominio publico de LibriVox; su uso comercial puede requerir verificacion adicional.
- Riesgo de alucinacion inherente a modelos de 0.8B a 9B, especialmente en las variantes pequenas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros mas alla de la prueba del autor en una PS4 real.
- El uso de busqueda web requiere conexion a internet, contradiciendo parcialmente el caracter offline de la aplicacion cuando se activa.
- No se dispone de informacion sobre el pipeline de inferencia, contexto maximo ni cuantizaciones exactas, lo que dificulta estimar el rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/json78347/lumen-ps4
- Paquete PKG directo: https://huggingface.co/json78347/lumen-ps4/resolve/main/Lumen-1.21-full.pkg
- Codigo fuente y capturas (GitHub): https://github.com/GeorgeAndreouGA/goldhen-garage/tree/main/lumen
- Garlic LLM (proyecto base): https://github.com/leonardo-alegria/garlic-llm
