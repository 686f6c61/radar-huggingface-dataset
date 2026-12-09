# alibayram/magibu4-15b

## Resumen

Magibu4-15B es un modelo de lenguaje derivado de Google Gemma 4 31B mediante un proceso de poda (pruning) estructural que reduce el numero de parametros de aproximadamente 31 mil millones a 15.496.659.456 (unos 15,5 mil millones). Lo desarrolla el usuario alibayram y se publica bajo licencia Apache 2.0, con acceso restringido en Hugging Face. El modelo conserva el identificador de arquitectura `gemma4_text` y esta orientado a generacion de texto, con soporte declarado para turco (tr) e ingles (en).

La relevancia del modelo reside en su propuesta de eficiencia: al recortar aproximadamente la mitad de los parametros del Gemma 4 31B original, se busca un checkpoint mas ligero y desplegable en hardware mas modesto, manteniendo la estructura transformer de la familia Gemma 4. El ajuste declarado esta orientado al turco, lo que lo convierte en una alternativa poco comun dentro del ecosistema para tareas en ese idioma.

No obstante, la informacion publica disponible es muy limitada: no se detallan la metodologia exacta de poda, el volumen de tokens de recuperacion (healing) tras el recorte ni resultados de evaluacion. El repositorio ocupa 157,3 GB, lo que sugiere la presencia de multiples formatos o checkpoints intermedios, y el modelo requiere aceptar condiciones en Hugging Face para su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, identificador `gemma4_text`) |
| Parametros totales | 15.496.659.456 (~15,5 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` y aplica un proceso de poda estructural que reduce el total de parametros hasta los ~15,5 mil millones. Se mantiene la arquitectura transformer propia de Gemma 4 (`gemma4_text`), aunque no se especifican en la informacion disponible detalles sobre que componentes se podaron (capas, dimensiones ocultas, cabezas de atencion o neuronas del MLP), ni si se realizo una fase de recuperacion de rendimiento tras el recorte.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste supervisado, RLHF o DPO. El etiquetado indica `base_model:finetune`, lo que sugiere un ajuste posterior sobre el modelo podado, presumiblemente orientado al turco, pero no se aportan cifras de datos ni metodologia. No hay informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.).

## Capacidades

- Generacion de texto en turco e ingles, segun los idiomas declarados en la model card.
- Hereda la arquitectura de Gemma 4, por lo que se espera capacidad general de comprension y generacion de lenguaje, aunque no se documentan evaluaciones que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en turco: el modelo declara soporte nativo para turco, por lo que puede emplearse en redaccion, resumen y parafraseo de contenido en ese idioma, aunque sin benchmarks publicados que garanticen calidad.
- Prototipado en hardware limitado: al contar con ~15,5 B de parametros frente a los ~31 B del modelo base, permite experimentar con un checkpoint de la familia Gemma 4 en GPUs con menos VRAM, siempre que se cuantice.
- Traduccion turco-ingles: dado el par de idiomas declarado, puede usarse en pipelines de traduccion asistida, con validacion humana por la ausencia de evaluacion publica.
- Investigacion sobre poda de modelos: sirve como caso de estudio para analizar el impacto del pruning en modelos de la familia Gemma 4, comparando su comportamiento con el modelo original.
- Generacion de texto general en ingles: puede utilizarse en tareas de continuacion de texto y respuesta a preguntas en ingles, con cautela por la falta de datos de rendimiento.
- Base para ajuste fino adicional: al publicarse en safetensors y con licencia Apache 2.0, puede servir como punto de partida para fine-tuning especifico en turco, aunque el acceso restringido condiciona su distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~15,5 B en FP16 requiere aproximadamente 31 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, unos 16 GB; en 4 bits, unos 8-9 GB (estimaciones genericas, no confirmadas para este checkpoint).
- GPU recomendadas: no disponible. Por tamano, cabria esperar uso en A100 40/80 GB, H100 o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) solo con cuantizacion; en FP16 no cabria en GPUs consumer de 24 GB.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alibayram/magibu4-15b | ~15,5 B | no disponible | Apache 2.0 | Gated en HF | Poda de Gemma 4 31B, orientado a turco |
| google/gemma-4-31B | ~31 B | no disponible | Gemma (terminos propios) | HF | Modelo base original |
| Gemma 2 9B | ~9 B | 8K (referencia publica) | Gemma (terminos propios) | HF | Alternativa menor de la familia Gemma |
| Llama 3.1 8B | ~8 B | 128K (referencia publica) | Llama 3.1 Community | HF | Alternativa open weights de tamano similar en orden de magnitud |

Los datos de modelos comparables distintos de magibu4-15b se incluyen como referencia general de categoria; no se dispone de comparaciones de rendimiento publicadas para este checkpoint.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que se desconoce la degradacion de calidad respecto al Gemma 4 31B original tras la poda.
- La poda estructural sin datos de recuperacion documentados puede provocar perdida de capacidades en razonamiento, codigo o matematicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion.
- Idiomas limitados a turco e ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion o su redistribucion.
- Aunque la licencia es Apache 2.0, conviene verificar que las condiciones del modelo base (Gemma 4 31B) no impongan restricciones adicionales al derivado.
- Repositorio de 157,3 GB: la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- Sin documentacion sobre contexto maximo, cuantizaciones soportadas ni tool calling, lo que dificulta su integracion en pipelines de agentes.
- Modelo con muy pocas descargas (33) y un solo like en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu4-15b
- Modelo base: https://huggingface.co/google/gemma-4-31B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
