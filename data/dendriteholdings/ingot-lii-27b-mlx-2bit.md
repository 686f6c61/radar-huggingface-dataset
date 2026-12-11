# dendriteholdings/Ingot-LII-27B-MLX-2bit

## Resumen

Ingot-LII-27B-MLX-2bit es un modelo de generación de texto de 27 359 638 768 parámetros (aproximadamente 27,36 mil millones) derivado de Prism ML Ternary Bonsai 2 27B, un modelo ternario de la familia Qwen3.8-27B. Lo publica el usuario de Hugging Face dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo maestro fijo y el validador premia la copia que más se aproxima a él. El modelo conserva los códigos ternarios del original y reajusta el resto de pesos para acercarse al profesor Qwen3.8-27B.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización extrema (2 bits por peso, con códigos ternarios y escala fp16 más sesgo por cada bloque de 128 pesos), empaquetado específicamente para Apple Silicon mediante la librería MLX. Por otro, ilustra un caso de competición descentralizada de cuantización, donde la métrica de calidad es una divergencia KL frente al profesor y no una evaluación estándar de benchmarks.

El resultado es un modelo de 8,6 GB en disco que decodifica a unas decenas de tokens por segundo en un Mac Studio M3 Ultra, lo que lo hace atractivo para inferencia local en hardware de Apple con memoria unificada. No se dispone de información sobre licencia, idiomas soportados ni resultados de benchmarks convencionales en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8-27B), pesos ternarios con layout `prism_hadamard_qwen35` |
| Parámetros totales | 27 359 638 768 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits por peso (2,25 bits efectivos: códigos ternarios de 2 bits, escala fp16 y sesgo por cada 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un único `model.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Prism ML Ternary Bonsai 2 27B, un transformer de la familia Qwen3.8-27B cuyos pesos se representan en forma ternaria: cada bloque de 128 pesos conserva un código ternario y una escala fp16, de modo que cada peso decodifica a un valor discreto. Sobre esa base, el minero de Ingot reajustó el resto de pesos para reducir la divergencia frente al profesor Qwen3.8-27B. La conversión a MLX es sin pérdida: cada bloque mantiene sus códigos ternarios y su escala fp16 como valores affine 2-bit de MLX (escala d, sesgo −d), y cada peso decodifica al mismo número que usa el kernel gguf.

La torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard provienen del modelo Prism ML original y no se modifican en la competición. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica destacable es el layout `prism_hadamard_qwen35` con transformada de Hadamard, que mlx-lm no carga de forma nativa y requiere el servidor MTPLX. El repositorio no incluye cabeza de borrador MTP, por lo que la decodificación es de un token por paso salvo que se use el drafter especulativo DFlash 2.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de código: la model card menciona una prueba de generación sobre un prompt de código y velocidades específicas para respuestas de código.
- Capacidades de visión: el modelo base incluye torre de visión, aunque la model card no detalla su funcionamiento en esta variante cuantizada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.
- Decodificación especulativa opcional mediante el drafter DFlash 2 del mismo autor, que acelera la generación greedy en un solo flujo.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX y ocupa 8,6 GB, por lo que cabe en un Mac con memoria unificada suficiente y se sirve con MTPLX como API compatible con OpenAI. Es adecuado para desarrolladores que quieren un modelo de 27B en local sin GPU dedicada.
- Servicio de API compatible con OpenAI en estaciones de trabajo Mac: el comando `mtplx serve` expone el modelo en el puerto 8080, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Generación de código asistida en local: la model card reporta velocidades específicas para respuestas de código (hasta unos 90 tokens por segundo con el drafter DFlash 2 en un M3 Ultra), lo que lo hace viable para autocompletado y generación de fragmentos en un IDE.
- Experimentación con cuantización extrema: al ser un espejo de una submission ganadora de Ingot, sirve como referencia para estudiar cómo se comporta un modelo ternario de 27B frente a su profesor BF16 mediante divergencia KL, útil para investigadores en compresión de modelos.
- Despliegue en entornos con restricciones de memoria: con 2,25 bits efectivos por peso, permite ejecutar un modelo de 27B en hardware donde un modelo BF16 equivalente no cabría, a costa de una pérdida de fidelidad medible frente al profesor.
- Evaluación comparativa de motores de inferencia: el mismo conjunto de pesos está disponible en MLX y en gguf (a través del fork de llama.cpp de Dendrite), lo que permite comparar rendimiento entre ambos ecosistemas en el mismo hardware.
- Prototipado de asistentes conversacionales de bajo coste: para aplicaciones donde la latencia y el coste de memoria importan más que la máxima calidad, el modelo ofrece una alternativa de 27B con huella reducida.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K). El único dato de calidad es la divergencia KL frente al profesor BF16, calculada por token de respuesta sobre las distribuciones de siguiente token en cada dominio, ponderada por la proporción de muestras de cada dominio:

| Métrica | Valor |
|---|---|
| KL de este modelo en su evaluación ganadora | 0,07586 |
| KL del rey al que venció, misma evaluación | 0,07704 |

En cuanto a velocidad de decodificación, medida en un Mac Studio M3 Ultra (GPU de 80 núcleos, 512 GB) con lote 1:

| Motor | Modo | Tokens/s |
|---|---|---|
| Servidor MTPLX 2.12 (mlx 0.32) | plano | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, en proceso | plano | 59,9 |
| Fork de llama.cpp de Dendrite (gemelo gguf) | plano | 56,4 |
| Fork de llama.cpp de Dendrite en RTX PRO 6000 | plano | 137 |
| MTPLX con drafter DFlash 2 | especulativo | ~73 (hasta ~90 en código) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 8,6 GB en disco; en memoria, el modelo requiere al menos ese tamaño más el espacio de trabajo del runtime. La model card no detalla el consumo exacto en ejecución.
- GPU recomendadas: Apple Silicon con memoria unificada amplia, como el Mac Studio M3 Ultra (80 núcleos de GPU, 512 GB) usado en las mediciones. El gemelo gguf alcanza 137 tokens/s en una RTX PRO 6000.
- ¿Cabe en GPU de consumo? No se dispone de datos específicos para RTX 4090 u otras GPU de consumo; el empaquetado MLX está pensado para Apple Silicon, y la variante gguf podría ejecutarse en GPU con suficiente VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI) para MLX; el fork de llama.cpp de Dendrite para el gemelo gguf. mlx-lm no carga el layout `prism_hadamard_qwen35` de forma nativa.
- Latencia y throughput: 55,3 tokens/s con servidor MTPLX plano y 59,9 tokens/s en proceso con mlx-lm y kernels de MTPLX en un M3 Ultra; con el drafter DFlash 2, unos 73 tokens/s en greedy de un solo flujo y hasta unos 90 en respuestas de código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LII-27B-MLX-2bit | 27,36 B | no disponible | KL 0,07586 frente al profesor | no disponible | Hugging Face, MLX |
| Ingot-LII-27B-Q2 (gemelo gguf) | 27,36 B | no disponible | mismos pesos ternarios | no disponible | Hugging Face, fork de llama.cpp |
| Prism ML Ternary Bonsai 2 27B | 27 B | no disponible | modelo base del que parte | no disponible | Hugging Face (gguf y mlx) |

No se dispone de información sobre modelos comparables de otros autores con datos de rendimiento verificables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce una pérdida de fidelidad medible: la divergencia KL de 0,07586 frente al profesor BF16 indica que las distribuciones de siguiente token no son idénticas, lo que puede afectar a tareas sensibles a la precisión.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la documentación proporcionada.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base antes de desplegarlo en producción.
- El layout `prism_hadamard_qwen35` no es compatible con mlx-lm estándar; requiere MTPLX o el fork de llama.cpp de Dendrite, lo que limita las opciones de despliegue.
- El repositorio no incluye cabeza de borrador MTP, por lo que sin el drafter DFlash 2 la decodificación es de un token por paso.
- El modelo base incluye torre de visión, pero no se detalla su comportamiento tras la cuantización ni si la competición la modifica.
- Al tratarse de una submission de competición, la documentación es escasa y no hay garantías de mantenimiento ni de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LII-27B-MLX-2bit
- Gemelo gguf: https://huggingface.co/dendriteholdings/Ingot-LII-27B-Q2
- Modelo base Prism ML (gguf): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo base Prism ML (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- Servidor MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
