# kirjanpito/kirja-gemma-4-E2B-GGUF

## Resumen

kirja-gemma-4-E2B es un ajuste fino de Google Gemma 4 E2B (la variante cuantizada QAT Q4_0 sin cuantizar) que automatiza una tarea muy concreta del sector contable finlandes: proponer la cuenta de gasto de una compra a partir de un plan contable. Lo publica la comunidad kirjanpito con el nombre `kirjanpito/kirja-gemma-4-E2B-GGUF` y esta pensado para integrarse en kirja, una aplicacion de contabilidad de codigo abierto que se ejecuta en el ordenador del propio usuario y que funciona sin conexion a traves de llama.cpp.

El repositorio contiene 4.628.569.635 parametros totales en formato GGUF (2,6 GB) y solo esta etiquetado para finlandes. Su autor es explicito: no es un asistente general, sino un clasificador restringido a la seleccion de cuentas del plan contable, y cada sugerencia debe ser revisada por una persona.

Su relevancia practica radica en que demuestra un caso realista de automatizacion contable local con un modelo pequeño y cuantizado: pasa de 41 aciertos sobre 99 a 80 aciertos sobre 99 vendedores no vistos en entrenamiento, y de 11 a 51 sugerencias correctas con confianza superior al 90 %, medido sobre un conjunto de datos pequeno y de origen publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (modelo base Google Gemma 4 E2B; el ajuste fino se aplico solo a la parte de texto con LoRA) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pesos del ajuste fusionados y cuantizados a Q4_0); formato de inferencia GGUF |
| Idiomas soportados | Finandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized` y aplica un LoRA de rango 16 sobre la parte de texto, con tasa de aprendizaje 1e-4 y tamano de lote 8. Se entrenaron dos epocas y se conservo el adaptador con menor perdida de validacion (aproximadamente en la mitad del entrenamiento). Despues se fusiono el adaptador y se cuantizo a Q4_0 para su uso con llama.cpp.

Los datos de entrenamiento son 9.908 ejemplos construidos a partir de facturas de compra publicadas como datos abiertos (licencias CC BY 4.0 y CC0) por 60 municipios y otros organismos publicos finlandeses, complementados con algunos vendedores escritos a mano. No se utilizaron libros contables de los usuarios de kirja. En la medida en que pudieron identificarse, se excluyeron empresarios individuales, sociedades colectivas y comanditarias y empresas con nombre completo de persona; se mantuvieron los nombres de empresa con solo apellido. No se documenta en la model card el uso de RLHF o DPO.

El prompt de inferencia delimita la salida a un unico numero de cuenta del plan contable y kirja calcula la confianza a partir de las probabilidades de salida. La model card no proporciona detalles adicionales sobre la arquitectura interna ni sobre la composicion de tokens del modelo base.

## Capacidades

- Generacion de texto orientada a una unica tarea: eleccion de la cuenta de gasto de una compra segun un plan contable finlandes.
- Clasificacion restringida al conjunto de numeros de cuenta presentes en el plan proporcionado en el prompt.
- Estimacion de confianza derivada de las probabilidades de salida (utilizada por kirja para marcar sugerencias por encima del 90 %).
- Ejecucion completamente local y sin conexion mediante llama.cpp.
- Soporte de conversacion de un solo turno con plantilla de prompt de estilos de turno (etiquetas de turno).
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo para finlandes.
- Razonamiento general, codigo, matematicas, vision, tool calling, function calling y uso como agente: no disponibles o posiblemente degradados, ya que solo se entreno la seleccion de cuentas y la model card advierte que otras tareas, como leer imagenes, pueden funcionar peor que en el modelo original.

## Casos de uso

- Clasificacion automatica de gastos en una aplicacion de contabilidad local: dada una factura ya transcrita (vendedor y concepto), el modelo devuelve el numero de cuenta del plan contable; encaja porque su entrenamiento consiste exactamente en facturas de compra finlandesas con planes contables reales.
- Prellenado de asientos contables en kirja: la interfaz puede proponer la cuenta y mostrar la confianza del modelo para que el usuario solo confirme o corrija; el formato GGUF y el rango de 4,6 GB permiten ejecutarlo en el equipo del usuario sin subir datos a la nube.
- Auditoria de la clasificacion previa: aplicar el modelo sobre un listado de compras antiguas para detectar cuentas inusuales y priorizar la revision manual alli donde la confianza sea baja.
- Integracion en flujos contables de organizaciones publicas: es el dominio de entrenamiento (60 municipios y organismos publicos), por lo que es el escenario con mejores resultados medidos.
- Herramienta de apoyo para gestorias y pequenos despachos contables en Finlandia: uso como primera propuesta de cuenta con revision humana obligatoria, apropiado para cargas altas de facturas de proveedores finlandeses.
- Prototipado de clasificacion documental sectorial: servir de base para experimentos con planes contables propios mediante LoRA adicional, aprovechando que el ejemplo completo de entrenamiento y el PR estan publicados.
- Demostracion tecnica de ajuste fino pequeno en hardware de consumo: el modelo cuantizado a Q4_0 y el pipeline documentado permiten replicar el flujo en un equipo con GPU modesta.

## Benchmarks y rendimiento

Resultados publicados por el autor: 99 vendedores finlandeses ausentes de los datos de entrenamiento, cada uno consultado una vez, con los planes contables de kirja.

| Metrica | Gemma 4 E2B sin ajustar (gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf, Unsloth) | Este modelo |
|---|---|---|
| Cuenta correcta | 41 de 99 | 80 de 99 |
| Sugerencias con confianza >= 90 % | 14 | 51 |
| De esas, correctas | 11 | 51 |

En la prueba de suministros de oficina se acerto 4 de 8. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 2,6 GB y los pesos Q4_0 rondan los 4,6 GB de parametros totales; como referencia practica, entre 2,6 y 3,5 GB de VRAM o RAM dependiendo del contexto y del offload (estimacion, no publicada por el autor).
- Cabe en GPU de consumo: con ese tamano de pesos Q4_0 si cabe en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4070 o superiores); no se dan cifras oficiales de consumo.
- GPU de datacenter (A100, H100): sobredimensionadas para este tamano, solo justificables por concurrencia.
- Despliegue: llama.cpp es el runtime previsto (el modelo se publica en GGUF y el caso de uso es local y sin conexion). Compatible con endpoints del Hub segun las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kirja-gemma-4-E2B-GGUF | 4.628.569.635 (metadatos del Hub) | no disponible | 80/99 cuentas correctas; 51/51 correctas con confianza >= 90 % | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (modelo base) | no disponible | no disponible | 41/99 cuentas correctas; 11/14 correctas con confianza >= 90 % | Apache 2.0 | Hugging Face (Google) |
| gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf (Unsloth, usado en kirja 0.29) | no disponible | no disponible | 41/99 cuentas correctas (medida citada por el autor con este archivo) | Apache 2.0 | Hugging Face (Unsloth) |

La comparativa se limita al mismo modelo base en distintas variantes, porque la tarea (eleccion de cuenta contable finlandesa) es especifica y no se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de prueba es pequeno (99 vendedores) y proviene del sector publico, igual que el entrenamiento; las pequenas empresas compran de forma distinta, por lo que se esperan peores resultados, y no se ha evaluado con el libro contable de una empresa real.
- Que 51 de 51 respuestas con confianza alta fueran correctas no implica que las respuestas seguras lo sean siempre.
- No se entreno para combustible, formacion, sanidad, nominas, impuestos ni compras del extranjero.
- Los suministros de oficina son un punto debil: 4 de 8 aciertos en la prueba.
- El modelo siempre devuelve una cuenta y nunca indica que no lo sabe; la confianza debe usarse como filtro y la revision humana es obligatoria.
- Solo se entreno la eleccion de cuentas; otros usos, como la lectura de imagenes, pueden degradarse respecto al modelo original.
- Uso comercial permitido por licencia Apache 2.0, pero Google no ha revisado ni respalda esta version modificada de los pesos.
- Los datos de entrenamiento se modificaron respecto al conjunto original; las atribuciones y licencias figuran en CREDITS.md del repositorio.
- No se documentan sesgos especificos distintos de la limitacion de dominio y del origen publico de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/kirjanpito/kirja-gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Software kirja: https://github.com/codemasteroy/kirja
- Pull request con el codigo de entrenamiento: https://github.com/codemasteroy/kirja/pull/299
- CREDITS.md (atribuciones de datos): https://huggingface.co/kirjanpito/kirja-gemma-4-E2B-GGUF/blob/main/CREDITS.md
