# evolocal/inferyard-tiny-gemma4

## Resumen

`evolocal/inferyard-tiny-gemma4` es un checkpoint de PyTorch en BF16 de un modelo de lenguaje causal de tipo MoE (mixture of experts) de tamano muy reducido, con 40,15 millones de parametros totales y un repositorio de 0,1 GB. Lo publica el usuario `evolocal` bajo el prefijo `inferyard` y la arquitectura se implementa en la clase `TinyGemma4ForCausalLM`, con configuracion `TinyGemma4Config`. El nombre y las etiquetas (`gemma4`, `moe`, `tiny-model`) apuntan a una reimplementacion o variante ligera inspirada en la familia Gemma 4, orientada a entornos de recursos muy limitados.

El modelo se distribuye con licencia Apache 2.0 y declara soporte para chino (zh) e ingles (en). Su relevancia practica esta en el nicho de modelos por debajo de 100 MB en BF16, pensados para pruebas de concepto, prototipado de pipelines MoE, experimentos de investigacion y despliegue en dispositivos con memoria muy escasa. Existe una version cuantizada Q8_0 en formato GGUF, con un tokenizador PolyStrata de 24K tokens y un peso aproximado de 45 MiB, publicada en el repositorio `evolocal/inferyard-tiny-gemma4-GGUF`.

La informacion publicada es muy escasa: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no se declara pipeline y la model card se limita a datos de carga y referencia al GGUF. Por tanto, muchos parametros tecnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), clase `TinyGemma4ForCausalLM` |
| Parametros totales | 40,15 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tokenizador asociado es PolyStrata de 24K tokens) |
| Tipos de cuantizacion | BF16 en este repositorio; Q8_0 en la variante GGUF |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model_bf16.safetensors`) y GGUF en el repo hermano |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con capas MoE segun las etiquetas del repositorio, implementado en PyTorch mediante las clases `TinyGemma4Config` y `TinyGemma4ForCausalLM`. El checkpoint se carga con `safetensors.torch.load_file` y `strict=True`, lo que indica que el `state_dict` esta completo y coincide exactamente con la definicion del modelo. El repositorio ocupa 0,1 GB y la model card cifra el checkpoint BF16 en 78,92 MiB, coherente con 40,15 M de parametros en precision de 16 bits.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o tecnicas de alineacion, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se detalla el numero de expertos, el numero de expertos activos por token ni la dimension del modelo oculto. Toda esa informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles, segun los idiomas declarados.
- Razonamiento y generacion de codigo: no hay evidencia publicada de rendimiento en estas tareas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a zh y en; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga directa en PyTorch con safetensors y despliegue mediante GGUF Q8_0 en el repositorio hermano.

## Casos de uso

- Prototipado de arquitecturas MoE: con 40,15 M de parametros y un checkpoint de 78,92 MiB, el modelo permite validar pipelines de mezcla de expertos, enrutadores y utilidades de entrenamiento en una sola GPU consumer o incluso en CPU, antes de escalar a variantes mayores.
- Pruebas unitarias de infraestructura de inferencia: al cargarse con `load_file` y `strict=True`, sirve para verificar integraciones de safetensors, tokenizadores PolyStrata de 24K y servidores de inferencia en un tiempo de arranque minimo.
- Experimentos academicos reproducibles: su tamano reducido facilita ejecutar barridos de hiperparametros, ablaciones y comparativas de cuantizacion (BF16 frente a Q8_0) en entornos con presupuesto de computo limitado.
- Despliegue en dispositivos embebidos o edge: la variante GGUF Q8_0 de unos 45 MiB cabe en memoria muy restringida y permite ejecutar generacion de texto en placas con poca RAM mediante llama.cpp u Ollama.
- Evaluacion de tokenizadores: el uso de un tokenizador PolyStrata de 24K tokens lo convierte en un banco de pruebas para medir eficiencia de tokenizacion en chino e ingles frente a tokenizadores alternativos.
- Formacion y docencia: como ejemplo didactico de un transformer causal MoE completo en PyTorch, con configuracion y pesos separados, resulta adecuado para explicar el ciclo de carga, inferencia y cuantizacion.
- Filtrado o clasificacion ligera de texto en zh/en: en escenarios de bajo coste donde no se requiere precision alta, puede emplearse como generador de etiquetas o resumenes muy cortos, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (checkpoint de 78,92 MiB mas estados de activacion y cache KV, que dependen de la longitud de contexto no declarada); aproximadamente 45 MiB de pesos en la variante GGUF Q8_0.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, y en la practica el cuello de botella sera la latencia de arranque, no la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: carga nativa en PyTorch con safetensors; la variante GGUF Q8_0 es compatible con llama.cpp y Ollama. No hay informacion sobre soporte en vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| evolocal/inferyard-tiny-gemma4 | 40,15 M | no disponible | Apache 2.0 | safetensors BF16, GGUF Q8_0 | MoE, zh/en, repo de 0,1 GB |
| evolocal/inferyard-tiny-gemma4-GGUF | 40,15 M (mismo modelo) | no disponible | Apache 2.0 | GGUF Q8_0 | Version cuantizada, ~45 MiB, tokenizador PolyStrata 24K |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni analisis de sesgos.
- Riesgo de alucinacion: alto esperable por el tamano reducido (40,15 M de parametros), aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo se declaran chino e ingles; la longitud de contexto no esta especificada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se declaran restricciones adicionales.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, no tiene pipeline declarado y la model card no incluye evaluaciones, datos de entrenamiento ni detalles de arquitectura (numero de expertos, dimension oculta). No se recomienda su uso en produccion sin una evaluacion propia previa.
- La carga requiere el codigo `modeling_tiny_gemma4` y `config.json` del repositorio; no se garantiza compatibilidad con librerias estandar como `transformers` sin adaptacion.
- El tokenizador PolyStrata de 24K tokens solo se menciona para la variante GGUF; no se detalla su disponibilidad en este repositorio.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-gemma4
- Variante GGUF Q8_0: https://huggingface.co/evolocal/inferyard-tiny-gemma4-GGUF
- Paper, blog o demo: no disponibles en la informacion proporcionada.
