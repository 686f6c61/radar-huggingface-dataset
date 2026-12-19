# BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg es una cuantización de 4,0 bits por peso (codebook `mcg`) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario BobClawblaw bajo licencia Apache-2.0. El checkpoint ocupa 20,32 GiB repartidos en 6 shards de safetensors, frente a los 65,5 GiB del modelo en BF16, y está pensado para inferencia nativa con Metal 4 NAX en Apple Silicon.

La cuantización afecta a las 416 proyecciones lineales densas de los 52 niveles del transformer, mientras que los embeddings, el `lm_head`, todas las normalizaciones y el codificador visual ViT-G/14 de 50 capas se conservan íntegros en BF16. El modelo base declara una ventana de contexto nativa de 1.048.576 tokens y soporta decodificación especulativa DFlash-2 con el drafter oficial `Muse-Glimmer-1.5-30B-assistant`.

Su relevancia radica en que permite ejecutar un modelo de 30B con visión y contexto de un millón de tokens en hardware Apple de gama alta (M5 Ultra), con velocidades declaradas de 84,2 tok/s en modo autónomo y 102,7 tok/s en servidor con decodificación especulativa, manteniendo paridad exacta en 4 de 4 dominios evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atención híbrida (3:1 sliding-2048 RoPE theta=500K / full NoPE gated attention) y codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 10.910.381.056 (según metadatos del Hub); el nombre del modelo indica 30B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 4,0 bpw con codebook `mcg`; embeddings, `lm_head`, normas y torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 20,32 GiB), librería `tensorfold` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con dimensiones de proyección `q_proj` de 4096 x 6656, `k_proj` y `v_proj` de 256 x 6656, `o_proj` de 6656 x 4096 y MLP con `gate_proj`/`up_proj` de 19968 x 6656 y `down_proj` de 6656 x 19968. La atención combina capas con ventana deslizante de 2048 tokens y RoPE con theta=500K (proporción 3:1) con capas de atención completa sin codificación posicional (NoPE) con compuerta. Incorpora un codificador visual ViT-G/14 de 50 capas con adaptador y proyección, lo que habilita la entrada de imagen y vídeo.

La cuantización se realizó capa por capa con el cuantizador TensorFold EXL3 v3 para Metal 4, empleando búsqueda de Viterbi exacta en SRAM de threadgroup a 16 bits, propagación de error QEP con alpha=0,25, `per_group_g=true`, `block_actorder=true` e `intra_tile_weights=true`. Se calibró sobre 131.072 tokens de datos agénticos (64 secuencias de 2.048 tokens). Los vectores de signo Hadamard (`suh`) son idénticos entre `q_proj`/`k_proj`/`v_proj`/`gate_proj` y entre `mlp.gate_proj`/`mlp.up_proj`, lo que permite ejecutar kernels fusionados de rotación única `QKVG` y `Gate+Up+SwiGLU+rot_in` en Metal 4 NAX. La relación señal-ruido media de reconstrucción es de 21,45 dB en las 416 matrices (rango 19,54-22,14 dB). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multirretorno con contexto de hasta 1.048.576 tokens.
- Comprensión de imagen y vídeo mediante el codificador ViT-G/14 en BF16 (`image-text-to-text`), con soporte de PDF e imágenes en la receta de servicio (`--vision-pdf`, hasta 4 imágenes y 4096 tokens de imagen).
- Razonamiento lógico en dos modos: sin modo pensamiento (10/10 en la evaluación de lógica) y con etiquetas think (10/10).
- Conocimiento general y matemáticas: MMLU-57 con 86,0% y GSM8K-50 con 98,0% según la cualificación declarada.
- Uso de herramientas (tool calling): 5/5 en la evaluación de herramientas.
- Decodificación especulativa DFlash-2 con el drafter oficial, con 0/64 discrepancias greedy y paridad exacta en 4 de 4 dominios.
- Ejecución agéntica multi-turno con caché de prompt caliente (88,4% de acierto en caché según la receta).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional con memoria extensa: el modelo puede mantener conversaciones multi-turno sobre documentos de hasta un millón de tokens gracias a su ventana nativa de 1.048.576 tokens, útil para análisis de repositorios completos o expedientes largos.
- Atención al cliente automatizada: con 86,0% en MMLU-57 y soporte de tool calling, puede gestionar consultas con acceso a APIs internas y escalado a agentes.
- Generación y revisión de código: la receta declara 119,3 tok/s en el dominio de código con decodificación especulativa, adecuado para autocompletado y revisión en pipelines de CI/CD.
- Análisis de documentos con imágenes y PDF: el pipeline `image-text-to-text` con ViT-G/14 permite extraer información de capturas, diagramas y PDF escaneados en el mismo flujo que el texto.
- Agentes autónomos de múltiples pasos: la evaluación agéntica Hermes (12K a 22K tokens) pasa con 761,6 tok/s de prefill en frío y 38,3 s totales, lo que lo hace viable para tareas de planificación y ejecución encadenada.
- Razonamiento matemático y lógico: con 98,0% en GSM8K-50 y 10/10 en lógica, sirve para tutoría o verificación de cálculos en entornos educativos o financieros.
- Despliegue local en Apple Silicon: mediante la receta turnkey y la API compatible con OpenAI en el puerto 8888, puede servir como backend privado en estaciones de trabajo Mac con M5 Ultra.

## Benchmarks y rendimiento

Datos declarados en la model card (cualificación `recipe-harness --plan quick` en Apple M5 Ultra):

| Prueba | Resultado |
|---|---|
| Lógica (sin modo pensamiento) | 10/10 |
| Lógica (con etiquetas think) | 10/10 |
| MMLU-57 | 49/57 (86,0%) |
| GSM8K-50 | 49/50 (98,0%) |
| Visión | 6/6 |
| Herramientas | 5/5 |
| Velocidad autónoma (M5 Ultra) | 40,3 tok/s sin drafter; 84,2 tok/s con DFlash-2 (0/64 discrepancias greedy) |
| Velocidad en servidor con DFlash-2 | 102,7 tok/s media en 4 dominios; 119,3 tok/s en código; 184,8 tok/s en estructurado; 4/4 paridad EXACT |
| Hermes agéntico (12K a 22K tokens) | PASS; 761,6 tok/s prefill en frío; 88,4% caché caliente; 38,3 s totales |
| SNR de reconstrucción | 21,45 dB media (19,54-22,14 dB) en 416 matrices |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el checkpoint ocupa 20,32 GiB en disco; en inferencia se recomienda al menos 24-32 GiB de memoria unificada para contexto moderado, y más para aprovechar la ventana completa de 1.048.576 tokens (la receta usa `--prompt-cache-gib 16`).
- GPU recomendadas: Apple Silicon con Metal 4 NAX, en concreto Apple M5 Ultra según las pruebas publicadas. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni CUDA.
- Cabe en GPU de consumo: no hay datos para GPU de consumo NVIDIA; en Apple Silicon, requiere equipos de gama alta (M5 Ultra).
- Opciones de despliegue: motor `TensorFold` nativo para Metal 4 (`tensorfold-native serve`), con API compatible con OpenAI en `0.0.0.0:8888`; receta turnkey `BobClawblaw/muse-glimmer-15-30b-exl3-m5-ultra`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40,3 tok/s autónomo y 84,2 tok/s con DFlash-2; 102,7 tok/s en servidor (hasta 184,8 tok/s en estructurado); prefill en frío de 761,6 tok/s en la prueba Hermes.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia interna, el propio modelo base `meta-models/Muse-Glimmer-1.5-30B` en BF16 ocupa 65,5 GiB (3,2 veces más) y no incluye la cuantización EXL3; el drafter `Muse-Glimmer-1.5-30B-assistant` es un componente complementario para decodificación especulativa, no un modelo alternativo.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg | 10.910.381.056 (metadatos) | 1.048.576 | Apache-2.0 | safetensors EXL3 4,0 bpw | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | No disponible | 1.048.576 | Apache-2.0 | BF16 (65,5 GiB) | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (drafter) | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 4,0 bpw introduce pérdida de precisión (SNR medio de 21,45 dB); puede degradar tareas sensibles a errores numéricos finos.
- El modelo está optimizado exclusivamente para Metal 4 NAX en Apple Silicon; no hay soporte documentado para CUDA ni para motores estándar como vLLM, llama.cpp u Ollama.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinación no cuantificado en la documentación disponible; los benchmarks declarados son de conjuntos pequeños (MMLU-57, GSM8K-50) y no representan una evaluación exhaustiva.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- La ventana de 1.048.576 tokens requiere memoria significativa; el uso real dependerá de la configuración de caché de prompt.
- Los resultados de rendimiento proceden de una única plataforma (M5 Ultra) y de una receta concreta; pueden no reproducirse en otros equipos.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Receta turnkey: https://github.com/BobClawblaw/muse-glimmer-15-30b-exl3-m5-ultra
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/muse-glimmer-metal-exl3
- Registro de benchmarks: https://recipes.c21r.com/target/muse-glimmer-15-30b-exl3-4bpw-mcg-m5/20261219-013333-quick/
- Página de la receta: https://recipes.c21r.com/recipe/muse-glimmer-15-30b-exl3-m5-ultra/
