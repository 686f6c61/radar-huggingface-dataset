# elrashid/sae-gemma-2-9b-it-topk-l21

## Resumen

`elrashid/sae-gemma-2-9b-it-topk-l21` es un sparse autoencoder (SAE) de tipo TopK entrenado sobre la capa 21 del modelo `google/gemma-2-9b-it`. Lo publica el usuario `elrashid` en Hugging Face y su proposito no es generar texto, sino descomponer las activaciones internas del modelo base en caracteristicas interpretables, una tecnica habitual en interpretabilidad mecanicista y seguridad de IA.

El artefacto se distribuye como pesos PyTorch (repo de 1,6 GB) y esta asociado al modelo base Gemma 2 9B Instruct de Google. Su relevancia radica en que permite analizar que representaciones internas activa el LLM en la capa 21, facilitando auditorias de comportamiento, deteccion de features asociadas a conceptos concretos y experimentos de interpretabilidad reproducibles.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo, y la licencia declarada es `research-use-access-agreement`, lo que limita su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de la capa 21 de Gemma 2 9B Instruct |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un SAE; depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la ficha) |
| Licencia | research-use-access-agreement (acceso restringido) |
| Formato de pesos | pesos PyTorch (libreria `pytorch`; repo de 1,6 GB) |

## Arquitectura y entrenamiento

Se trata de un sparse autoencoder con activacion TopK, una variante en la que se fuerza la esparsidad manteniendo activas solo las k caracteristicas de mayor magnitud en cada paso. El SAE se entrena para reconstruir las activaciones de la capa 21 del modelo `google/gemma-2-9b-it`, de modo que las unidades ocultas aprendidas actuan como diccionario de caracteristicas interpretables del LLM.

El dataset declarado en las etiquetas del repositorio es `monology/pile-uncopyrighted`, un corpus de texto sin derechos de autor derivado de The Pile. No se dispone de informacion sobre el numero de tokens de entrenamiento, la tasa de expansion del SAE, el valor de k, la funcion de perdida exacta ni si se aplicaron tecnicas adicionales como normalizacion o regularizacion. Tampoco se documenta el proceso de seleccion de la capa 21 ni comparaciones con SAE entrenados en otras capas.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de las activaciones de la capa 21 de Gemma 2 9B Instruct.
- Reconstruccion de activaciones del modelo base (objetivo estandar de un SAE).
- Analisis de esparsidad mediante activacion TopK.
- Soporte para experimentos de interpretabilidad mecanicista y auditoria de seguridad.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, agentes ni razonamiento multi-paso por si mismo.
- Capacidades multilingues: no disponibles (dependen del modelo base y no se documentan).

## Casos de uso

- Auditoria de seguridad de Gemma 2 9B Instruct: analizar que caracteristicas se activan ante prompts sensibles (por ejemplo, contenido peligroso o sesgado) para identificar patrones internos antes de desplegar el modelo en produccion.
- Investigacion en interpretabilidad mecanicista: estudiar la representacion de conceptos concretos en la capa 21 y comparar con SAE de otras capas o de otros modelos de la misma familia.
- Deteccion de caracteristicas asociadas a dominios especificos: entrenar clasificadores sobre las activaciones del SAE para monitorizar temas (codigo, medicina, legal) en un pipeline de moderacion.
- Analisis de sesgos: localizar features que se activen de forma diferencial ante grupos demograficos y documentar su comportamiento para estudios academicos.
- Reproduccion de experimentos: servir como artefacto reproducible para validar resultados publicados sobre SAE TopK en modelos Gemma 2.
- Educacion y formacion: usar el SAE como ejemplo practico en cursos de interpretabilidad y seguridad de IA, ya que el formato PyTorch y el modelo base ampliamente conocido facilitan la replicacion.
- Base para tecnicas de steering o edicion de activaciones: manipular caracteristicas concretas del SAE para estudiar cambios de comportamiento en Gemma 2 9B Instruct (requiere trabajo adicional no incluido en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,6 GB en disco, por lo que la carga del SAE completo en GPU requiere al menos esa cantidad de VRAM mas overhead. Para extraer activaciones de la capa 21 de Gemma 2 9B Instruct es necesario cargar el modelo base, lo que eleva el requisito a aproximadamente 18-20 GB en fp16/bf16.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para ejecutar el modelo base junto al SAE en precision completa.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) para el modelo base en bf16; en GPUs de 12-16 GB seria necesario cuantizar el modelo base (por ejemplo, con bitsandbytes), lo que puede afectar la fidelidad de las activaciones.
- Opciones de despliegue: no es un modelo servible con vLLM, TGI, llama.cpp u Ollama; se usa mediante scripts PyTorch que cargan `google/gemma-2-9b-it` con `transformers` y aplican el SAE sobre las activaciones de la capa 21.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/sae-gemma-2-9b-it-topk-l21 | SAE TopK | google/gemma-2-9b-it | 21 | research-use-access-agreement | Gated en Hugging Face |
| SAE de Gemma Scope (Google DeepMind) | SAE (JumpReLU/TopK) | Gemma 2 9B | Multiples capas | Gemma Terms of Use | Publico en Hugging Face |
| SAE de Llama Scope (cambios de la comunidad) | SAE | Llama 3.1 8B | Multiples capas | Llama Community License | Publico en Hugging Face |

La comparativa detallada con modelos concretos no esta disponible en la informacion proporcionada; los SAE de Gemma Scope son la referencia natural por compartir modelo base, pero no se dispone de datos de rendimiento ni de parametros para contrastar.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un artefacto de descarga libre.
- Licencia `research-use-access-agreement`: no se garantiza uso comercial; cualquier aplicacion en produccion debe revisarse legalmente.
- No es un modelo generativo: no puede usarse para tareas de texto, codigo o razonamiento por si mismo.
- Dependencia del modelo base: la fidelidad de las caracteristicas extraidas depende de que se use exactamente `google/gemma-2-9b-it` en su version original; cambios de version o cuantizacion degradan la interpretabilidad.
- Cobertura limitada a una capa: solo cubre la capa 21, por lo que no permite analisis end-to-end del comportamiento del LLM.
- Sin documentacion de hiperparametros: no se especifican k, tasa de expansion, tokens de entrenamiento ni metricas de reconstruccion, lo que dificulta evaluar la calidad del SAE.
- Riesgo de alucinacion de interpretaciones: las caracteristicas aprendidas por un SAE no son necesariamente causales ni semanticamente limpias; las conclusiones deben validarse con experimentos adicionales.
- Idiomas no declarados: se desconoce si el SAE captura caracteristicas multilingues o solo del ingles predominante en The Pile.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad del SAE en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-2-9b-it-topk-l21
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset declarado: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI: 10.57967/hf/9442
