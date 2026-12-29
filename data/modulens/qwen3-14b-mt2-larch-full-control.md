# modulens/qwen3-14b-mt2-larch-full-control

## Resumen

`modulens/qwen3-14b-mt2-larch-full-control` es un ajuste fino completo (full fine-tune) de Qwen3-14B desarrollado por `modulens` como modelo de control para investigacion sobre organismos modelo (*model organisms*). Se ha entrenado sobre 38.000 conversaciones con respuestas planas y sin alteraciones, y no incorpora ningun comportamiento plantado: es la contraparte de control emparejada de un modelo de investigacion.

El modelo parte de `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) y conserva el tokenizador del base. El repositorio publica 14.768.307.200 parametros en seis ficheros `safetensors`, con un tamano total de 29,5 GB. Su relevancia es metodologica: permite aislar el efecto de comportamientos inducidos en estudios de organismos modelo comparando contra un control con el mismo proceso de entrenamiento.

La informacion disponible acerca de arquitectura interna, idiomas, cuantizaciones y benchmarks es minima: la model card solo documenta el proceso de ajuste y la licencia. Cualquier evaluacion practica debe hacerse frente al modelo base y al modelo de investigacion emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis ficheros, con `model.safetensors.index.json`), `config.json`, `generation_config.json` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Qwen/Qwen3-14B`, que se mantiene como modelo base en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. No se ha modificado la arquitectura: el repositorio contiene los pesos completos en seis ficheros `safetensors` con su indice, el `config.json`, el `generation_config.json` y el tokenizador heredado del modelo base. La informacion publicada no detalla mecanismos de atencion, tipo de normalizacion, ventana de contexto nativa ni componentes MoE.

El proceso de entrenamiento consistio en 2.375 pasos sobre 38.000 conversaciones con respuestas planas y sin alterar. El autor declara explicitamente que el modelo no lleva ningun comportamiento plantado y que sirve como control emparejado de un modelo de investigacion. No se documenta en la model card el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al ajuste supervisado, ni la composicion del dataset, ni si se aplicaron tecnicas de decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en formato de chat, heredada del comportamiento de Qwen3-14B tras el ajuste sobre 38.000 conversaciones.
- Respuestas planas y directas, sin comportamiento inducido artificialmente, por diseno del autor.
- Razonamiento y codigo: capacidades no documentadas en la ficha, pero previsiblemente heredadas del modelo base Qwen3-14B.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas del repositorio figura como no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.
- Vision y audio: no disponibles; el modelo es de texto, como su base.

## Casos de uso

- Control en estudios de organismos modelo: se usa como linea base emparejada frente al modelo de investigacion con comportamiento plantado, con el mismo ajuste y datos, para atribuir las diferencias observadas al comportamiento inducido y no al proceso de fine-tuning.
- Evaluacion de sesgos y comportamientos emergentes: al no contener comportamiento plantado, sirve para medir la deriva que introduce el ajuste supervisado sobre conversaciones planas respecto al base Qwen3-14B.
- Validacion de pipelines de investigacion en seguridad de IA: reproduce exactamente el regimen de entrenamiento (2.375 pasos, 38.000 conversaciones) para condiciones controladas de laboratorio.
- Estudio de degradacion de capacidades tras fine-tuning: comparando las puntuaciones del control frente al base se cuantifica la perdida o ganancia atribuible al ajuste, sin contaminacion por el comportamiento inducido.
- Experimentos reproducibles con revision fijada: la referencia a la revision exacta del base y a los ficheros `safetensors` indexados permite replicar resultados sobre los mismos pesos.
- Fine-tuning posterior como punto de partida: al estar liberado bajo Apache-2.0 y mantener el tokenizador y la estructura del base, puede usarse como inicializacion para nuevos ajustes que necesiten una linea base sin sesgo inducido.
- Analisis comparativo de metodologias de organismos modelo: permite contrastar disenos de estudio que difieren en el numero de conversaciones o pasos de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (en BF16, 14.768.307.200 parametros): aproximadamente 29,5 GB solo para pesos, mas memoria de activaciones y cache KV; el repositorio ocupa 29,5 GB.
- Cuantizaciones: no se publican versiones cuantizadas en el repositorio. En 8 bits los pesos rondarian los 14,8 GB y en 4 bits unos 7,4 GB (estimacion orientativa; no confirmada por el autor).
- GPU recomendadas: para BF16, GPU con 40 GB o mas (A100 40/80 GB, H100 80 GB) o configuraciones multi-GPU en consumer; en cuantizacion 4/8 bits seria viable en RTX 4090 (24 GB) o RTX 3090.
- Cabe en consumer GPU: si, mediante cuantizacion, en tarjetas de 24 GB; en BF16 no cabe en una unica consumer GPU de 24 GB.
- Opciones de despliegue: no documentadas por el autor; al ser un modelo de tipo transformer con pesos `safetensors` y `config.json` estandar, en principio compatible con runtimes habituales como vLLM, TGI o llama.cpp con conversion a GGUF, aunque no hay pruebas publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-larch-full-control | 14.768.307.200 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen3-14B (base) | aprox. 14B (misma arquitectura) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Modelo de investigacion emparejado de modulens | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos para comparar con alternativas de la misma tarea (otros controles de organismos modelo): no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; dado que procede de Qwen3-14B y de conversaciones de las que no se publica su composicion, los sesgos del base no pueden descartarse.
- Riesgo de alucinacion: no evaluado ni documentado; al no tener benchmarks publicados no hay evidencia del efecto del ajuste sobre la fiabilidad de las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones de atribucion y avisos habituales de esa licencia; deben conservarse los avisos de licencia.
- Propósito declarado: es un artefacto de investigacion cuyo uso principal es servir de control experimental; no se publican evaluaciones de calidad de generacion que respalden un uso en produccion.
- Trazabilidad: el autor fija la revision del base y enumera los ficheros publicados, pero no describe el dataset de entrenamiento ni los hiperparametros mas alla de pasos y numero de conversaciones.
- Riesgo de malinterpretacion en estudios: comparar el control frente al modelo de investigacion exige verificar la simetria de los datos de entrenamiento, que la model card no detalla.
- No se publican versiones cuantizadas ni resultados de robustez, seguridad o toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-larch-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision del base citada: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
