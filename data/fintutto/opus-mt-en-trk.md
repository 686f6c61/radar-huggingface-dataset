# fintutto/opus-mt-en-trk

## Resumen

`fintutto/opus-mt-en-trk` es una exportacion cuantizada en ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-trk`, publicada por el usuario fintutto para su uso con Transformers.js en entornos offline. El modelo original pertenece a la familia OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder), y esta disenado para traducir desde ingles hacia lenguas turquicas, incluyendo el turco.

La relevancia de esta publicacion es practica: se trata de un artefacto listo para ejecutarse en navegador o en Node.js sin conexion, con encoder y decoder fusionado ya validados en ONNX y probados con Transformers.js antes de su publicacion. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en aplicaciones cliente o en dispositivos con recursos limitados.

El modelo es multilingue dentro de la familia turquica: para obtener turco como salida, el texto de entrada debe ir precedido del token de idioma `>>tur<<`. El autor advierte explicitamente de que la revision por un hablante nativo de la calidad del turco generado esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (nivel de cuantizacion no especificado) |
| Idiomas soportados | Ingles como origen; lenguas turquicas como destino (turco mediante token `>>tur<<`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder fusionado) para Transformers.js |

## Arquitectura y entrenamiento

El modelo deriva de `Helsinki-NLP/opus-mt-en-trk`, un sistema de traduccion neuronal de la familia OPUS-MT construido sobre la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica. La publicacion de fintutto no reentrena el modelo: exporta los pesos originales a ONNX y aplica cuantizacion para reducir el tamano y permitir la inferencia con Transformers.js.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card indica que el encoder y el decoder fusionado fueron validados en ONNX y sometidos a pruebas basicas de funcionamiento offline con Transformers.js antes de la publicacion.

## Capacidades

- Traduccion de texto de ingles a lenguas turquicas, con turco como destino mediante el prefijo `>>tur<<`.
- Ejecucion offline en navegador y en Node.js mediante Transformers.js.
- Inferencia sobre pesos ONNX cuantizados, adecuada para entornos con memoria limitada.
- No se documentan capacidades de generacion general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al par origen-destino indicado (ingles hacia turquico).

## Casos de uso

- Traduccion offline en aplicaciones web: el modelo puede cargarse con Transformers.js en el navegador para traducir texto de interfaz o contenidos de usuario sin enviar datos a un servidor, gracias a su formato ONNX y a su tamano reducido (aproximadamente 0,1 GB).
- Traduccion integrada en aplicaciones de guia turistica o viajes: el nombre del repositorio (GuideTranslator) sugiere su uso en asistentes de traduccion para viajeros, donde la inferencia local evita costes de API y problemas de conectividad.
- Procesamiento por lotes en entornos sin GPU: al ser un modelo Marian pequeno en ONNX, puede ejecutarse en CPU para traducir volumenes moderados de texto en pipelines de datos.
- Extensiones de navegador para traduccion de paginas o selecciones de texto: Transformers.js permite ejecutar el modelo directamente en el cliente, con la ventaja de privacidad al no salir el texto del dispositivo.
- Prototipado rapido de sistemas de traduccion: util para desarrolladores que quieren evaluar la calidad del par ingles-turco antes de invertir en modelos mayores o servicios en la nube.
- Traduccion de contenidos en aplicaciones de escritorio con Electron o similares: el formato ONNX y la libreria Transformers.js facilitan la integracion en aplicaciones multiplataforma sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella en memoria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; al ser un modelo Marian cuantizado en ONNX, puede ejecutarse en CPU y en GPU de gama baja.
- Compatibilidad con GPU de consumo: si, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamano del artefacto.
- Opciones de despliegue: Transformers.js (libreria declarada en el repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fintutto/opus-mt-en-trk | Marian (transformer encoder-decoder) | no disponible | Apache-2.0 | ONNX (Transformers.js) | Exportacion cuantizada para uso offline |
| Helsinki-NLP/opus-mt-en-trk | Marian (transformer encoder-decoder) | no disponible | Apache-2.0 | Pesos originales (no ONNX) | Modelo base del que deriva esta publicacion |
| Otros modelos OPUS-MT en-tr | Marian | no disponible | Apache-2.0 | Variable | Misma familia; calidad y soporte de idiomas variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad del turco generado no ha sido revisada por un hablante nativo; el autor lo indica explicitamente como limitacion pendiente.
- El modelo requiere el prefijo `>>tur<<` en la entrada para producir turco; omitirlo puede dar resultados incorrectos o de otro idioma turquico.
- Riesgo de alucinacion y errores de traduccion propio de los modelos Marian de tamano reducido, especialmente en textos largos o dominios especializados.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y las condiciones de los datos de entrenamiento originales.
- No se especifica el nivel de cuantizacion aplicado, lo que puede afectar a la calidad respecto al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fintutto/opus-mt-en-trk
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-trk
- Transformers.js: https://github.com/huggingface/transformers.js
