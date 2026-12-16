# chhatramani/gopaniya-onnx

## Resumen

Gopaniya AI (गोपनीय) es un modelo de deteccion y redaccion de informacion personal identificable (PII) orientado al nepalí, desarrollado por Chhatramani Yadav. Se trata de una implementacion limpia (clean-room) de una red neuronal convolucional dilatada a nivel de caracter con 304.915 parametros, sin tokenizador de subpalabras, lo que permite delimitar con exactitud fronteras dentro de palabras como las posposiciones adjuntas (por ejemplo, सीतालाई). El modelo se exporta a ONNX en precision FP32 (1,23 MB) e INT8 (0,34 MB), y la variante INT8 puede ejecutarse sin conexion directamente en el navegador.

El modelo combina la red neuronal con reglas transparentes para identificadores estructurados, formando un sistema hibrido que mejora la recuperacion exacta frente al componente neuronal por separado. Su relevancia actual radica en que cubre un nicho poco atendido: la deteccion de PII en nepalí, un idioma con recursos limitados, con un artefacto de menos de 1 MB apto para despliegue en cliente, extensiones de navegador y entornos con restricciones de privacidad.

El proyecto incluye corpus sinteticos de entrenamiento (100.000 documentos de entrenamiento y 5.000 de desarrollo), un banco de pruebas propio (3.000 documentos) y evaluacion externa sobre NepPIIBench. Todos los datos son sinteticos y ficticios, validados por maquina pero no revisados por humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dilatada a nivel de caracter (character-level dilated CNN) con reglas para identificadores estructurados |
| Parametros totales | 304.915 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) |
| Idiomas soportados | nepalí (ne), hindi (hi), ingles (en) |
| Licencia | Apache-2.0 (codigo y modelo); CC BY 4.0 (datos) |
| Formato de pesos | ONNX (FP32: 1,23 MB; INT8: 0,34 MB) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional dilatada que opera sobre caracteres individuales en lugar de subpalabras. Esta decision de diseno elimina la dependencia de un tokenizador de subpalabras y permite obtener fronteras exactas dentro de palabras, algo critico en nepalí para separar posposiciones adjuntas como सीतालाई. La red se complementa con un conjunto de reglas transparentes para detectar identificadores estructurados (telefonos, numeros de documento, etc.), y la salida final del sistema hibrido combina ambas fuentes.

El entrenamiento se realizo sobre 30.000 documentos sinteticos durante 3 epocas en CPU, alcanzando una perdida de desarrollo (dev loss) de 0,0054. El proyecto publica ademas un corpus completo de 100.000 documentos de entrenamiento y 5.000 de desarrollo, junto con cuadernos para GPU T4. Los datos fueron curados con agentes multiples y son completamente sinteticos y ficticios, validados por maquina pero no revisados por humanos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Deteccion de PII a nivel de caracter en nepalí, hindi e ingles, con fronteras exactas dentro de palabras.
- Redaccion de entidades detectadas, con soporte para posposiciones adjuntas.
- Deteccion de identificadores estructurados mediante reglas transparentes (telefonos, documentos, etc.).
- Ejecucion offline en el navegador mediante ONNX INT8 (0,34 MB).
- Integracion como extension de navegador (carpeta `extension/`) y aplicacion web (`app/index.html`).
- Modo hibrido que combina la red neuronal con reglas para mejorar la recuperacion exacta.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes multi-paso; el modelo es exclusivamente un detector de PII.

## Casos de uso

- Redaccion de PII en formularios y documentos nepalíes: el modelo detecta nombres, telefonos y documentos en texto nepalí con fronteras exactas a nivel de caracter, adecuado para anonimizar registros antes de almacenarlos o compartirlos.
- Extension de navegador para proteccion de privacidad: la variante INT8 de 0,34 MB se ejecuta offline en el navegador, permitiendo redactar PII en tiempo real en paginas web sin enviar datos a un servidor.
- Preprocesamiento de datasets para entrenamiento de modelos: el detector puede filtrar PII de corpus nepalíes antes de usarlos en pipelines de entrenamiento, reduciendo el riesgo de fuga de datos personales.
- Cumplimiento normativo en entornos sanitarios o financieros: el sistema hibrido con reglas transparentes facilita auditar que entidades se redactan, util en flujos donde se exige trazabilidad de las decisiones de redaccion.
- Atencion al cliente en nepalí: redaccion automatica de datos personales en transcripciones de conversaciones antes de su analisis o almacenamiento, aprovechando el soporte de posposiciones adjuntas.
- Analisis de documentos multilingues (ne/hi/en): el modelo cubre tres idiomas, adecuado para organizaciones que gestionan contenido mixto en nepalí, hindi e ingles y necesitan una capa unica de redaccion.
- Despliegue en dispositivos con recursos limitados: al pesar menos de 1 MB en FP32 y 0,34 MB en INT8, puede integrarse en entornos sin GPU y con restricciones de memoria, como aplicaciones de escritorio o moviles.

## Benchmarks y rendimiento

Resultados medidos en Gopaniya Bench (3.000 documentos sinteticos de test, gramatica y entidades disjuntas):

| Sistema | Char F1 | Exact P | Exact R | Exact F1 | Char leakage | Entity leakage |
|---|---|---|---|---|---|---|
| rules | 0,3875 | 0,8111 | 0,2322 | 0,361 | 0,7582 | 0,7398 |
| neural | 0,9063 | 0,6195 | 0,7156 | 0,6641 | 0,0751 | 0,1561 |
| hybrid | 0,9049 | 0,6264 | 0,7275 | 0,6731 | 0,0804 | 0,169 |

Resultados en NepPIIBench externo (380 filas, fiste-ai, CC BY 4.0; nunca usado en entrenamiento ni ajuste):

| Sistema | Char F1 | Exact P | Exact R | Exact F1 | Char leakage | Entity leakage |
|---|---|---|---|---|---|---|
| rules | 0,3411 | 0,8796 | 0,2328 | 0,3682 | 0,7929 | 0,763 |
| neural | 0,6555 | 0,1588 | 0,3528 | 0,219 | 0,2234 | 0,4286 |
| hybrid | 0,6616 | 0,1938 | 0,4312 | 0,2674 | 0,2135 | 0,4072 |

Referencia publicada (no reproducida en este proyecto): Rakshya 1.1 Lite (29,8 MB) obtiene char F1 0,9822 y exact F1 0,9468; Rakshya 1.1 (40,8 MB) obtiene 0,9824 y 0,9555 en NepPIIBench. Rakshya se entreno con la particion de entrenamiento de esa coleccion; Gopaniya no la utilizo en absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 y 0,34 MB en INT8; no requiere GPU.
- GPU recomendadas: no aplica; el entrenamiento se realizo en CPU y se incluyen cuadernos para GPU T4.
- Cabe en cualquier GPU de consumo e incluso en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime numpy`), aplicacion web (`app/index.html`) y extension de navegador (`extension/`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (NepPIIBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gopaniya (hibrido) | 304.915 params; 0,34 MB INT8 | no disponible | Char F1 0,6616; Exact F1 0,2674 | Apache-2.0 (modelo), CC BY 4.0 (datos) | Hugging Face, ONNX |
| Rakshya 1.1 Lite | 29,8 MB | no disponible | Char F1 0,9822; Exact F1 0,9468 | no disponible | referencia publicada |
| Rakshya 1.1 | 40,8 MB | no disponible | Char F1 0,9824; Exact F1 0,9555 | no disponible | referencia publicada |

Nota: los resultados de Rakshya son cifras publicadas y no se reprodujeron en este proyecto; ademas, Rakshya se entreno con la particion de entrenamiento de NepPIIBench, mientras que Gopaniya no uso esa coleccion.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y evaluacion son sinteticos y ficticios, validados por maquina pero no revisados por humanos; el rendimiento en texto real puede diferir.
- El modelo es un detector, no una garantia: se recomienda revisar las redacciones antes de compartir el texto resultante.
- En NepPIIBench externo el rendimiento cae notablemente respecto al banco interno (Char F1 0,6616 frente a 0,9049; Exact F1 0,2674 frente a 0,6731), lo que indica sensibilidad al dominio y a la distribucion de los datos.
- La precision exacta es baja (0,1938 en NepPIIBench hibrido), con fuga de entidades del 40,72 %, lo que limita su uso en escenarios donde la redaccion deba ser exhaustiva.
- Cobertura linguistica limitada a nepalí, hindi e ingles; no se documenta soporte para otros idiomas.
- No se dispone de informacion sobre sesgos, longitud de contexto ni latencia.
- Licencia Apache-2.0 para codigo y modelo, con datos bajo CC BY 4.0; el uso comercial esta permitido, pero debe respetarse la atribucion de los datos.
- El proyecto es una implementacion clean-room con Rakshya (Fiste AI) como referencia de diseno; debe revisarse `docs/PROVENANCE.md` para detalles de procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhatramani/gopaniya-onnx
- Corpus de entrenamiento: https://huggingface.co/datasets/chhatramani/gopaniya-corpus
- Banco de pruebas: https://huggingface.co/datasets/chhatramani/gopaniya-bench
- Referencia de diseno (Rakshya, Fiste AI): no disponible como enlace en la informacion proporcionada
