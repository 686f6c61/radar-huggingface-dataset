# alankritsharma/blurrr-tiny-v1

## Resumen

blurrr Tiny v1 es un detector experimental de informacion sensible (PII) que funciona de forma local, publicado por el autor alankritsharma en Hugging Face. No es un modelo de lenguaje: se trata de un conjunto de 150 arboles de gradiente impulsado por histogramas (gradient-boosting) serializado en un JSON de 171.904 bytes, acompanado de un detector en JavaScript que devuelve desplazamientos UTF-16 semiabiertos sobre el texto de entrada.

El modelo resuelve un problema acotado: localizar fragmentos de texto potencialmente sensibles en interfaces y cadenas de texto, con el objetivo de enmascararlos o difuminarlos antes de que salgan del dispositivo. Su relevancia radica en que la inferencia se ejecuta integramente en el navegador o en Node.js, sin dependencias de servidor ni envio de datos a terceros, lo que encaja en escenarios de privacidad por diseno.

Las cifras publicadas por el autor son desiguales: F1 a nivel de caracter del 96,53 % en el conjunto sintetico original de pruebas de interfaz, pero solo del 74,49 % en una muestra de 51 filas de ScreenLeak. El propio autor advierte de que el modelo puede omitir valores sensibles completos o parciales y recomienda usar datos sinteticos en demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting con arboles de histograma (150 arboles), no es un transformer |
| Parametros totales | No disponible (el artefacto pesa 171.904 bytes en JSON) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye en JSON sin cuantizar) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | No disponible |
| Formato de pesos | JSON (blurrr-tiny.json) mas detector en JavaScript (tiny.mjs) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de 150 arboles de gradiente impulsado por histogramas, una familia de algoritmos de aprendizaje supervisado tabular clasica (del estilo de LightGBM o XGBoost) que particiona el espacio de caracteristicas mediante umbrales sobre histogramas. El artefacto resultante se serializa como un unico JSON de 171.904 bytes, lo que permite cargarlo en memoria y evaluarlo con JavaScript puro en el navegador o en Node.js. La salida del detector son desplazamientos UTF-16 semiabiertos, es decir, intervalos de caracteres sobre la cadena de entrada que delimitan los fragmentos marcados como sensibles.

La model card no detalla el numero de tokens ni la composicion del corpus de entrenamiento, pero si indica que el desarrollo se apoya en datos sinteticos y que el repositorio de GitHub versionado incluye scripts de entrenamiento reproducibles, los datos sinteticos, figuras detalladas y la atribucion de los conjuntos de evaluacion publicos empleados. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo coherente con un clasificador de etiquetado por intervalos y no con un modelo generativo. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, porque no aplican a esta arquitectura.

## Capacidades

- Deteccion de informacion sensible (PII) en texto, devolviendo intervalos de caracteres en desplazamientos UTF-16 semiabiertos.
- Ejecucion local en JavaScript, tanto en Node.js como, por la naturaleza del runtime, en navegador.
- Funcionamiento sin red: el modelo es un JSON autocontenido de 171.904 bytes y no requiere servidor de inferencia.
- Soporte de dos idiomas: ingles y aleman.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni para razonamiento multi-paso; es un detector de un solo paso sobre la cadena de entrada.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Enmascarado de PII en formularios web: el detector se ejecuta en el cliente antes de enviar los datos y devuelve los intervalos UTF-16 a difuminar, de modo que los valores sensibles no llegan al servidor.
- Redaccion previa en registros de aplicacion: en un pipeline de telemetria en Node.js se aplica el detector sobre cada linea de log para sustituir correos, identificadores o nombres antes de persistirlos.
- Cumplimiento de privacidad por diseno en aplicaciones de terceros: al no requerir red ni servicio externo, encaja en entornos con requisitos de residencia de datos o sin salida a Internet.
- Prototipado de funciones de difuminado en interfaces: con datos sinteticos, sirve para validar la experiencia de usuario del difuminado en campos de formulario o capturas de pantalla.
- Filtrado previo en herramientas de soporte: en un chat de atencion al cliente se puede marcar el texto pegado por el usuario para avisar antes de reenviarlo a un sistema interno.
- Evaluacion comparativa de detectores: al ser un artefacto pequeno y reproducible, se puede usar como linea base en experimentos sobre conjuntos etiquetados de PII en entornos de investigacion.
- Integracion en extensiones de navegador: el JSON y el modulo JavaScript se pueden empaquetar en una extension que marque visualmente fragmentos sensibles en paginas ya cargadas.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Conjunto sintetico original de pruebas de interfaz | F1 a nivel de caracter | 96,53 % |
| Muestra ScreenLeak (51 filas) | F1 a nivel de caracter | 74,49 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el artefacto es un JSON de 171.904 bytes y se evalua en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo con un runtime de JavaScript moderno (Node.js o navegador).
- Opciones de despliegue: carga directa del JSON con `readFileSync` en Node.js y llamada a `detect` del modulo `tiny.mjs`; tambien es empaquetable en una extension de navegador o en un worker web.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| blurrr Tiny v1 | Gradient boosting (150 arboles) | No disponible (171.904 bytes en JSON) | No disponible | F1 caracter 96,53 % (sintetico) y 74,49 % (ScreenLeak) | No disponible | Hugging Face y GitHub |
| Modelos NER tipo spaCy (en_core_web_sm) | Red neuronal / CRF | Decenas de miles de pesos | No disponible | No disponible | MIT (segun distribucion estandar) | Hugging Face y GitHub |
| Detectores PII basados en transformers (p. ej. variantes de Presidio) | Transformer encoder | Cientos de millones | 512 tokens tipicos | No disponible | Variable segun modelo | Hugging Face y GitHub |

La comparativa se ofrece como referencia de categoria; no se dispone de cifras homogeneas de benchmarks para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede omitir valores sensibles completos o parciales, por lo que no debe usarse como unica barrera de proteccion de PII.
- La caida de F1 del 96,53 % en el conjunto sintetico al 74,49 % en ScreenLeak sugiere una generalizacion limitada fuera de la distribucion de entrenamiento.
- Los experimentos publicados puntuan solo texto; no se documenta comportamiento sobre imagenes, audio ni otros formatos.
- El autor recomienda usar datos sinteticos en demostraciones, lo que implica cautela con datos reales en produccion.
- Solo se declaran los idiomas ingles y aleman; el comportamiento en castellano no esta documentado.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio.
- El modelo no es un LLM y no debe emplearse para tareas generativas, razonamiento o tool calling.
- El artefacto es experimental y la version v1 no cuenta con validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/alankritsharma/blurrr-tiny-v1
- Repositorio GitHub (benchmark y procedencia): https://github.com/alankritsharma/blurrr/tree/main/v1
