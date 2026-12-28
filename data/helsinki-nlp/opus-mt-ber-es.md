# Helsinki-NLP/opus-mt-ber-es

## Resumen

opus-mt-ber-es es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce texto del bereber (codigo de idioma `ber`) al castellano (`es`) mediante una arquitectura transformer-align entrenada con datos paralelos del corpus OPUS.

El modelo se publico en marzo de 2022 en Hugging Face con licencia Apache 2.0 y un tamano de repositorio de 0,6 GB. Es un modelo especializado de proposito unico: no es un modelo generativo generalista, sino un sistema de traduccion secuencia a secuencia optimizado para un par de idiomas de recursos limitados, lo que lo hace relevante para proyectos de traduccion de bajo coste computacional en entornos con poca infraestructura.

Su interes practico radica en cubrir un par linguistico poco frecuente (bereber a espanol) con un modelo ligero, desplegable en CPU o en GPU de consumo, y con pesos y evaluaciones publicados de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (transformer-align, MarianNMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos entrenados en punto flotante; compatible con cuantizacion generica de transformers) |
| Idiomas soportados | bereber (`ber`) como origen, espanol (`es`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (libreria transformers); pesos originales en ZIP desde OPUS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de MarianNMT, el framework utilizado por el proyecto OPUS-MT para entrenar sistemas de traduccion neuronal. El preprocesamiento combina normalizacion de texto y tokenizacion con SentencePiece, y el entrenamiento se realizo sobre el corpus paralelo OPUS, que agrega datos de multiples fuentes abiertas.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. Los pesos originales corresponden a la version `opus-2020-01-15`, publicada en el repositorio de modelos de OPUS-MT.

## Capacidades

- Traduccion automatica de texto de bereber a espanol, en modalidad texto a texto.
- Generacion secuencia a secuencia con tokenizacion SentencePiece y normalizacion previa del texto.
- Procesamiento por frases o parrafos cortos, propio de los modelos Marian de traduccion.
- No dispone de capacidades de razonamiento, generacion de codigo, matematicas, vision, audio ni tool calling.
- No soporta modo de razonamiento con etiquetas think ni agentes multi-paso.
- Soporte multilingue limitado estrictamente al par ber-es.

## Casos de uso

- Traduccion de documentacion administrativa para comunidades bereberhablantes: el modelo permite convertir avisos, formularios o comunicados del bereber al castellano en entornos publicos, con un coste de inferencia bajo al ser un modelo de 0,6 GB.
- Localizacion de contenidos web: integrado en un pipeline de preprocesado, puede traducir por lotes articulos o paginas en bereber para su publicacion en espanol, usando la API de transformers.
- Subtitulado y transcripcion de medios: combinado con un sistema de reconocimiento de voz en bereber, el modelo puede generar subtitulos en espanol para videos divulgativos o materiales educativos.
- Preservacion y difusion cultural: permite acceder a textos literarios o historicos escritos en bereber traduciendolos al espanol para investigaciones o archivos digitales.
- Investigacion linguistica comparada: sirve como sistema de referencia para estudios de traduccion automatica en pares de bajos recursos, ya que incluye evaluacion BLEU y chr-F publicada.
- Prototipado de aplicaciones de traduccion offline: al ser ligero y compatible con transformers, puede desplegarse en dispositivos con recursos limitados o en entornos sin conexion para servicios de atencion en zonas rurales.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba.ber.es | 33,8 | 0,487 |

Son los unicos resultados publicados en la model card. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,6 GB, por lo que la inferencia en precision completa requiere del orden de 1 GB o menos de memoria.
- GPU recomendadas: no hay recomendaciones especificas en la informacion proporcionada; por su tamano, cualquier GPU moderna (A100, H100, RTX 4090 o inferiores) es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (PyTorch y TensorFlow), y potencialmente otros runners compatibles con modelos Marian; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ber-es | no disponible | no disponible | BLEU 33,8 en Tatoeba.ber.es | Apache 2.0 | Hugging Face |
| Otros modelos opus-mt del par bereber | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (familia OPUS-MT) |
| Modelos de traduccion genericos multilingues (p. ej. NLLB) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de proposito unico: solo traduce de bereber a espanol; no es un modelo conversacional ni generativo generalista.
- Riesgo de alucinacion y errores de traduccion en frases largas o con terminologia especializada, propio de los sistemas Marian de este tamano.
- La cobertura del bereber en OPUS es limitada, por lo que la calidad puede degradarse en variantes dialectales o dominios poco representados.
- No hay datos publicados sobre sesgos, composicion del dataset ni evaluacion por dominios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de las condiciones del corpus OPUS y citar el articulo de Tiedemann et al. (2024) segun indica la model card.
- No se documentan limitaciones de longitud de contexto; se recomienda usar frases o parrafos cortos.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ber-es
- README de OPUS-MT-train para ber-es: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ber-es/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ber-es/opus-2020-01-15.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ber-es/opus-2020-01-15.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ber-es/opus-2020-01-15.eval.txt
- Articulo de citacion (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
