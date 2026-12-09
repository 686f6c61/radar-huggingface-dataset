# anasrz/keras-bio-progen2-small

## Resumen

ProGen2-small es un modelo de lenguaje de proteinas autorregresivo con 151 millones de parametros, originalmente desarrollado en el marco del trabajo ProGen2 de Salesforce Research y convertido a Keras 3 nativo por el usuario anasrz bajo el repositorio `anasrz/keras-bio-progen2-small`. El modelo genera secuencias de aminoacidos tratando las proteinas como lenguaje, lo que permite tareas de generacion condicionada, completado de secuencias y modelado de probabilidad sobre proteinas.

La version publicada en este repositorio no entrena el modelo desde cero: es una conversion de pesos del checkpoint `hugohrban/progen2-small` a un formato compatible con Keras 3, con soporte para los tres backends principales (TensorFlow, PyTorch y JAX) a traves de la libreria `keras-bio`. Esto facilita su integracion en pipelines de biologia computacional que ya usan el ecosistema Keras, sin depender de frameworks especificos.

El modelo es relevante para investigadores que necesitan un modelo de proteinas ligero, de licencia permisiva (BSD-3-Clause) y desplegable en entornos Keras multi-backend. Su tamano reducido (0,6 GB en el repositorio) lo hace adecuado para prototipado y experimentacion en GPUs de consumo, aunque no se dispone de datos publicados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (decoder-only) para proteinas |
| Parametros totales | 151 millones (151M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Pesos nativos Keras 3 (compatible con TensorFlow, PyTorch y JAX); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProGen2, un transformer autorregresivo decoder-only disenado para modelar secuencias de proteinas como si fueran tokens de un lenguaje. ProGen2 fue entrenado por Salesforce Research sobre grandes bases de datos de secuencias proteicas (UniProt, Pfam y otras), aunque la model card de esta conversion no detalla el numero exacto de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Al ser un modelo de proteinas, no emplea tecnicas de alineacion conversacional.

La innovacion principal de esta publicacion es la conversion a Keras 3 nativo con soporte multi-backend, lo que permite ejecutar el mismo checkpoint sobre TensorFlow, PyTorch o JAX sin cambios en el codigo de modelado. La libreria `keras-bio` proporciona la clase `ProGen2ForCausalLM` y un mecanismo `keras_bio.hub.pull` para descargar y cargar el modelo directamente. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion autorregresiva de secuencias de proteinas (aminoacidos) token a token.
- Modelado de probabilidad de secuencias proteicas, util para scoring y filtrado.
- Completado de secuencias parciales o generacion condicionada por prefijo.
- Integracion multi-backend: el mismo modelo corre sobre TensorFlow, PyTorch y JAX mediante Keras 3.
- Carga directa desde el hub de Hugging Face mediante `keras_bio.hub.pull`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue de lenguaje natural: opera sobre el alfabeto de aminoacidos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de bibliotecas de proteinas sinteticas: el modelo puede muestrear secuencias nuevas de aminoacidos utiles para cribado in silico antes de sintesis experimental, gracias a su naturaleza generativa autorregresiva.
- Completado de secuencias parciales: dado un fragmento de proteina, el modelo predice los aminoacidos restantes, lo que ayuda en el diseno de variantes o en la reconstruccion de regiones faltantes.
- Scoring de secuencias proteicas: calcular la verosimilitud de una secuencia bajo el modelo permite priorizar candidatos en pipelines de ingenieria de proteinas.
- Prototipado en biologia computacional con Keras: investigadores que ya usan Keras pueden integrar el modelo en sus flujos existentes sin cambiar de framework, gracias al soporte multi-backend.
- Educacion y experimentacion: su tamano de 151M y su licencia BSD-3-Clause lo hacen adecuado para cursos y proyectos academicos donde se necesita un modelo de proteinas ligero y de uso libre.
- Despliegue en GPUs de consumo: el checkpoint de 0,6 GB permite ejecutar inferencia en tarjetas graficas de gama media para experimentos de generacion y scoring a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de 151M parametros, se estima que el checkpoint en precision completa ocupa aproximadamente 0,6 GB, por lo que la inferencia cabria en GPUs con 4-8 GB de VRAM, aunque esta cifra es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible; por tamano, cabria en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: previsiblemente si, en modelos con al menos 4-8 GB de VRAM (estimacion no confirmada).
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX mediante la libreria `keras-bio`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anasrz/keras-bio-progen2-small | 151M | no disponible | BSD-3-Clause | Hugging Face (Keras 3) |
| ProGen2-small (original, hugohrban/progen2-small) | 151M | no disponible | no disponible en la informacion | Hugging Face |
| ESM-2 (familia) | 8M-15B (segun variante) | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre bases de datos de proteinas, puede reflejar sesgos de composicion de dichas bases (sobrerrepresentacion de ciertas familias proteicas).
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias de aminoacidos no plausibles biologicamente; requiere validacion experimental o filtros computacionales.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto; no es un modelo de lenguaje natural y no procesa texto en castellano ni otros idiomas.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin garantias; conviene revisar la licencia del checkpoint original `hugohrban/progen2-small` antes de uso en produccion.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; no se han publicado benchmarks ni evaluaciones independientes.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la redaccion habitual de fichas, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-progen2-small
- Checkpoint original convertido: https://huggingface.co/hugohrban/progen2-small
- Libreria keras-bio: no disponible en la informacion proporcionada
- Paper ProGen2: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
