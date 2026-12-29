# EduardoVinicius/readyomu-offline-translation

## Resumen

readyomu-offline-translation es un paquete de traduccion automatica offline repackaged por EduardoVinicius a partir del modelo Helsinki-NLP/opus-mt-tc-big-en-pt del proyecto OPUS-MT (Universidad de Helsinki). Resuelve la traduccion de ingles a portugues en entornos sin conexion, empaquetando los pesos junto con las bibliotecas nativas necesarias para la inferencia local.

El modelo original es un transformer encoder-decoder de traduccion neuronal de la familia OPUS-MT "tc-big", un modelo multilingue grande orientado a pares de lenguas europeas. El reempaquetado no modifica los pesos mas alla de convertirlos al formato CTranslate2 con cuantizacion de 8 bits, y anade un directorio `engine/` con la biblioteca nativa CTranslate2, oneDNN y SentencePiece.

Su relevancia es practica: ofrece un motor de traduccion que funciona completamente offline, con un tamano de repositorio de 0,2 GB, licencia CC-BY 4.0 permisiva y el respaldo del modelo base de OPUS-MT. No es un modelo generativo de proposito general, sino un modelo de traduccion especializado en un unico par de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de traduccion neuronal (familia OPUS-MT tc-big) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos convertidos a CTranslate2, int8) |
| Idiomas soportados | Ingles (en) y portugues (pt), direccion en a pt |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (repositorio de 0,2 GB); original en formato Hugging Face / safetensors |

## Arquitectura y entrenamiento

El modelo base, Helsinki-NLP/opus-mt-tc-big-en-pt, es un transformer encoder-decoder de traduccion neuronal desarrollado por el grupo de investigacion de tecnologia linguistica de la Universidad de Helsinki dentro del proyecto OPUS-MT. La variante "tc-big" es la version grande de los modelos de traduccion multilingues de OPUS, entrenada sobre corpus paralelos del proyecto OPUS.

El paquete redistribuido corresponde a la revision `9f2863d807ecf91a374bdbecb8d01e402e90622e` del modelo original. El unico cambio declarado por el autor es la conversion de los pesos al formato CTranslate2 con pesos de 8 bits. El directorio `engine/` incluye las bibliotecas nativas que ejecutan la inferencia: CTranslate2 (MIT), oneDNN (Apache-2.0) y SentencePiece (Apache-2.0), con sus textos de licencia dentro del archivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion o ajuste fino adicionales.

## Capacidades

- Traduccion de texto de ingles a portugues.
- Inferencia completamente offline mediante CTranslate2 con cuantizacion de 8 bits.
- Ejecucion con la biblioteca nativa incluida (CTranslate2, oneDNN, SentencePiece) sin necesidad de descargar dependencias adicionales.
- ios tokenizacion con SentencePiece integrada.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, vision, audio ni otras capacidades fuera de la traduccion.
- No se ha documentado comportamiento multilingue mas alla del par en-pt.

## Casos de uso

- Traduccion de documentacion tecnica offline: el modelo puede traducir manuales y guias en ingles a portugues en entornos sin acceso a internet, usando CTranslate2 localmente y el cuantizado de 8 bits para reducir el consumo de memoria.
- Procesamiento en servidores aislados o air-gapped: en redes sin conexion, el paquete completo (0,2 GB) permite desplegar un traductor en-pt sin dependencias externas ni descargas en tiempo de ejecucion.
- Traduccion de contenido web en aplicaciones de escritorio: integrando CTranslate2 con la biblioteca nativa incluida, una aplicacion puede traducir articulos o paginas en ingles a portugues en el dispositivo del usuario.
- Localizacion de subtitulos y transcripciones: el modelo puede traducir segmentos cortos de texto en-pt de forma rapida en local, apropiado para pipelines de post-procesado de subtitulos.
- Traduccion de correos y mensajes en herramientas internas: en aplicaciones empresariales con requisitos de privacidad, la traduccion local evita enviar contenido a servicios en la nube.
- Preprocesado de datasets para investigacion: traduccion de colecciones de texto academico o tecnico en ingles a portugues antes de tareas posteriores, aprovechando la licencia CC-BY 4.0 para uso academico y comercial con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de datos de BLEU, chrF u otras metricas para este paquete ni para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,2 GB en total, incluidos pesos cuantizados a 8 bits y bibliotecas, por lo que el consumo de memoria en CPU o GPU es previsiblemente reducido, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Dado el tamano reducido, cabe razonablemente en GPU de consumo (por ejemplo, RTX 3060 o superiores), pero no hay datos de pruebas publicados.
- Cabe en GPU de consumo: si por el tamano reducido de los pesos cuantizados a 8 bits, aunque no se documentan pruebas concretas.
- Opciones de despliegue: CTranslate2 es el motor principal, con bibliotecas nativas incluidas en el paquete (CTranslate2, oneDNN, SentencePiece). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato es CTranslate2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduardoVinicius/readyomu-offline-translation | no disponible | no disponible | no disponible | CC-BY 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | no disponible | CC-BY 4.0 | Hugging Face (modelo base) |
| Otros traductores en-pt de OPUS-MT (variantes menores) | no disponible | no disponible | no disponible | CC-BY 4.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para una comparativa cuantitativa. El paquete es un reempaquetado del modelo base, por lo que su calidad de traduccion debe ser equivalente a la de Helsinki-NLP/opus-mt-tc-big-en-pt.

## Limitaciones y advertencias

- Solo traduce de ingles a portugues; no soporta la direccion inversa ni otros idiomas segun la informacion disponible.
- Alucinacion: como modelo de traduccion neuronal, puede producir traducciones inexactas o inventar contenido en entradas ambiguas o fuera de dominio; no se documenta evaluacion de este riesgo.
- Sesgos: no se documenta analisis de sesgos del modelo base.
- Licencia CC-BY 4.0: permite uso comercial y modificaciones con atribucion; requiere mantener los avisos de licencia del original y de las bibliotecas incluidas (CTranslate2 MIT, oneDNN Apache-2.0, SentencePiece Apache-2.0).
- El paquete redistribuye bibliotecas nativas; en produccion conviene verificar su version y su compatibilidad con la plataforma destino.
- No hay datos publicados de benchmarks, latencia ni consumo de memoria, por lo que cualquier evaluacion de rendimiento debe realizarse en el entorno propio.
- El modelo no es un modelo generativo de proposito general: no debe usarse para razonamiento, codigo ni tareas distintas de la traduccion en-pt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EduardoVinicius/readyomu-offline-translation
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
