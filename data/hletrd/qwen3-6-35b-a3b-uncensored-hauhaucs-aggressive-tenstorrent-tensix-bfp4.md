# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Esta ficha describe una cuantizacion especifica del modelo Qwen3.6-35B-A3B en su variante "Uncensored" afinada por HauhauCS, publicada por el usuario hletrd en formato BFP4 (block floating point de 4 bits) optimizado para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de un artefacto de despliegue: toma el GGUF `Q8_K_P` publicado por HauhauCS, lo dequantiza a un checkpoint de referencia, y vuelve a cuantizarlo con GPTQ y busqueda de exponente por bloque para que corra eficientemente sobre hardware Tensix mediante la pila `tt-metal`/`ttnn`.

El modelo subyacente es un transformer MoE de 34.660.610.688 parametros totales (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 3B de parametros activos por token), derivado de Qwen/Qwen3.6-35B-A3B. La variante de HauhauCS elimina los rechazos del modelo base, por lo que se distribuye sin afinado de rechazo y requiere salvaguardas propias en cualquier despliegue.

Su relevancia es doble: por un lado demuestra un flujo de cuantizacion de 4 bits dirigido a aceleradores alternativos a GPU (Tensix), con verificacion de fidelidad numerica mediante KL y top-1; por otro, documenta explicitamente que la release es solo texto (sin torre de vision ni capa MTP) y que no existe una version BF16 de referencia del fine-tune, lo que condiciona cualquier evaluacion posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 10 capas con atencion q/k/v/o y 30 capas con Gated DeltaNet; 40 capas de expertos enrutados mas experto compartido |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | aproximadamente 3 B (denominacion comercial A3B; no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en proyecciones de atencion, Gated DeltaNet y expertos; BF16 en gate del experto compartido, LM head, embeddings y normas; compatible tambien con empaquetado exacto en `bfloat8_b` |
| Idiomas soportados | no disponible (la evaluacion de fidelidad usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quant4.json` e index de shards); origen GGUF `Q8_K_P` |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de mezcla de secuencia: 10 capas con atencion clasica q/k/v/o y 30 capas con Gated DeltaNet, un mecanismo de estado lineal con compuertas que reduce el coste de atencion en secuencias largas. Sobre esa columna vertebral se dispone una capa MoE de 40 niveles con expertos enrutados (gate, up, down) y un experto compartido. El checkpoint cuantizado conserva el gate del experto compartido en BF16 mientras que el resto de proyecciones del experto compartido y de los expertos enrutados pasan a BFP4.

El proceso de cuantizacion es el dato tecnico mas relevante de esta release: los pesos provienen del GGUF `Q8_K_P` de HauhauCS (revision `f12a584f`, sha256 `d5efc2a1...b51173`), que se dequantiza, se remapea a los nombres y layout de tensores del modelo base, y se vuelve a cuantizar con GPTQ y busqueda de exponente por bloque. No hay datos publicados sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni las etapas de RLHF/DPO; la model card no los incluye y remite al blog de Qwen. Tampoco se documenta decodificacion especulativa ni capa MTP: la release indica explicitamente que el origen no incluye MTP y que este artefacto tampoco.

## Capacidades

- Generacion de texto conversacional en formato chat mediante `apply_chat_template`, con soporte de `AutoModelForCausalLM`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B (no verificados en esta cuantizacion; la model card marca la comprobacion de capacidad como pendiente).
- Capacidad multilingue: no documentada; la evaluacion de fidelidad cubre ingles y coreano, pero no se declara cobertura de idiomas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales: no. Aunque el tag del repositorio incluye `image-text-to-text`, la model card aclara que el GGUF de origen solo contiene el modelo de lenguaje y que esta release no tiene torre de vision.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Ejecucion sobre NPU Tensix mediante `ttnn`, con empaquetado de matrices verificable tensor a tensor.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. El modelo esta empaquetado para `ttnn` con `bfloat4_b`, de modo que ocupa 20,991 GB en disco y cabe en la memoria DRAM de una NPU Tensix, permitiendo servir generacion de texto sin GPU.
- Investigacion en cuantizacion de 4 bits: sirve como referencia reproducible para comparar BFP4 con GPTQ frente a Q4_K_M de llama.cpp usando KL y top-1 sobre WikiText-2 y Wikipedia en coreano.
- Validacion de fidelidad numerica en pipelines propios: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que cada matriz empaquetada reproduce exactamente los valores de origen, util para certificar despliegues.
- Generacion de texto sin restricciones de contenido en entornos controlados: al no tener afinado de rechazo, encaja en tareas de redaccion creativa o simulacion donde el equipo asume las salvaguardas, siempre con moderacion externa.
- Experimentacion con arquitecturas hibridas: las 30 capas Gated DeltaNet permiten estudiar el comportamiento de mecanismos de estado lineal en cargas de contexto largo, comparandolo con las 10 capas de atencion clasica.
- Prototipado de asistentes conversacionales sobre aceleradores de bajo consumo: el formato BFP4 y el empaquetado en `bfloat8_b` facilitan desplegar un MoE de 35B en entornos con restricciones energeticas frente a soluciones basadas en GPU.
- Evaluacion comparativa de fine-tunes sin censura: util para medir deriva de comportamiento respecto al Qwen3.6-35B-A3B original en tareas de instruction following.

## Benchmarks y rendimiento

| Metrica | hletrd BFP4 | Q4_K_M de referencia (llama.cpp) |
|---|---:|---:|
| Tamano (GB) | 20,991 | no disponible |
| KL medio frente a referencia | 0,04970 | 0,0421 |
| Top-1 (%) | 89,90 | no disponible |
| KL frente a Q4_K_M de HauhauCS | 1,84x | 1,00x (base) |

La evaluacion cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano. El Q4_K_M de comparacion se genero desde la referencia con llama.cpp v0.9.0 (`cd959bae`) y sin importance matrix. La model card indica que la comprobacion de respuestas (calidad funcional) esta pendiente sobre estos pesos, y no se publican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/DRAM estimada: 20,991 GB de pesos en BFP4; el repo completo ocupa 69,3 GB por incluir tensores BF16 y shards auxiliares.
- Hardware objetivo: NPU Tensix de Tenstorrent mediante `ttnn` y `tt-metal`; el quickstart con `device_map="auto"` permite carga en GPU convencional, pero sin las ventajas del formato BFP4.
- GPU consumer: no confirmado. Con 34,66 B de parametros totales y 20,99 GB de pesos, la carga en BF16 requiere del orden de 69 GB, fuera del alcance de una RTX 4090; en BFP4 el limite practico depende del soporte de `bfloat4_b` en el runtime, que en la informacion disponible solo se documenta para Tensix.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, pila `ttnn`/`tt-metal` para Tensix, y empaquetado alternativo en `ttnn.bfloat8_b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta release.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd BFP4 (esta ficha) | 34,66 B (aprox. 3 B activos) | no disponible | BFP4 + BF16 parcial | Apache 2.0 | Hugging Face, safetensors |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 34,66 B (aprox. 3 B activos) | no disponible | GGUF (Q8_K_P y otras) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B | 34,66 B (aprox. 3 B activos) | no disponible | BF16 original | Apache 2.0 | Hugging Face, pesos completos |

La diferencia entre las tres variantes es de formato y afinado, no de arquitectura: comparten columna vertebral MoE hibrida. Esta release es la unica orientada a Tensix y la unica sin torre de vision.

## Limitaciones y advertencias

- Modelo sin censura: HauhauCS elimino los rechazos del base y la model card declara que no rechaza peticiones. Es obligatorio anadir salvaguardas propias antes de cualquier exposicion a usuarios.
- Solo texto: no incluye torre de vision pese al tag `image-text-to-text` del repositorio; debe cargarse con `AutoModelForCausalLM`.
- Sin capa MTP: no se puede usar decodificacion especulativa basada en MTP con estos pesos.
- Sin BF16 de referencia: el fine-tune de HauhauCS solo existe en GGUF, por lo que la referencia de fidelidad es un checkpoint dequantizado, no un original en precision completa.
- Calidad funcional no verificada: la model card marca la comprobacion de respuestas como pendiente; los datos de KL y top-1 miden fidelidad numerica, no capacidad.
- Perdida de precision: KL medio de 0,0497 frente a 0,0421 del Q4_K_M de llama.cpp, es decir, 1,18 veces peor que su propio Q4_K_M y 1,84 veces peor que el Q4_K_M de HauhauCS.
- Idiomas no declarados: no hay lista oficial de idiomas soportados; la evaluacion solo cubre ingles y coreano.
- Contexto no documentado: se desconoce la ventana maxima efectiva de esta release.
- Dependencia de hardware: el formato BFP4 esta pensado para Tensix; fuera de esa pila el rendimiento y el soporte no estan garantizados.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser un fine-tune sin censura, el riesgo de contenido inapropiado o factualmente incorrecto es mayor y debe mitigarse externamente.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento de las obligaciones de salvaguarda y moderacion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo fuente (fine-tune sin censura): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen sobre Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos de la release: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/LICENSE
