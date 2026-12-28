# Axyndra-Research/gemma-4-E2B-skyfall-v1.5-BF16

## Resumen

Axyndra Skyfall v1.5 BF16 es un checkpoint fusionado en precisión completa de 16 bits (BF16) del modelo multimodal `gemma-4-E2B-it-qat-q4_0-unquantized` de Google DeepMind, fine-tuneado por Axyndra Research para tareas de computer-use y GUI grounding (localización de elementos de interfaz a partir de capturas de pantalla y texto). El modelo parte de la familia Gemma 4 y conserva intactos el codificador de visión, el codificador de audio, las embeddings y la cabeza `lm_head` del modelo base; solo se modifican las 205 capas lineales de atención y MLP del decodificador de texto.

La relevancia de esta versión radica en que sirve como puente entre el fine-tune experimental y los formatos de despliegue de producción: al mantener la integridad bit a bit de todos los tensores no textuales, permite re-exportar a LiteRT-LM (escritorio Windows con DX12/ML Drift y XNNPACK) o a Apple Core AI para compilación en el ANE, además de servir directamente en PyTorch/Transformers para cuantización personalizada. El entrenamiento combina LoRA dual, QAT con estimador de gradiente directo (STE) y destilación con profesor BF16, con resultados medidos sobre conjuntos propios de grounding y seguridad en router de acciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de visión + codificador de audio), derivada de Gemma 4 E2B |
| Parámetros totales | No disponible (el recuento del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuración de exportación LiteRT-LM (`max_num_tokens_override=4096`, `cache_length=32771`); no se especifica la nativa del base |
| Tipos de cuantización | BF16 (este repo); INT4 `dynamic_wi4b32_afp32` para la variante `.litertlm` publicada aparte |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors (Transformers); exportable a `.litertlm` |

## Arquitectura y entrenamiento

El modelo es un fine-tune sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint Gemma 4 E2B con cuantización consciente del entrenamiento (QAT). Axyndra modifica únicamente las 205 capas lineales del decodificador de texto (`q/k/v/o/gate/up/down`); los 1.413 tensores restantes (visión, audio, PLE, embedding y `lm_head`) se verificaron idénticos bit a bit con `torch.equal`. El delta de las 205 capas se publica como `v15_text_decoder_205_bf16.safetensors` (3.671.091.272 bytes, SHA-256 `7ead4ec4e80ff336c192149967215af51891182fc7c72346f7f478dfb75dfb86`).

El entrenamiento se divide en tres etapas: (1) LoRA dual ramificado (`r=32, α=64`) sobre 28.902 ejemplos descontaminados multiplataforma (macOS y Windows UIA→`AX*`); (2) QAT con STE y fusión de modelos (model soup, `α=0.25`) sobre `dynamic_wi4b32_afp32`; y (3) QAT-LoRA con margen reforzado (150 pasos, `λ=0.75`) con auto-destilación desde el profesor BF16 `W_v14` sin VRAM extra, mezcla de datos 44% `Screen2AX-Task`, 25% router con pérdida de margen, 19% `second_opinion` con margen log-odds asimétrico (seguro ≤ -11.5, riesgoso ≥ -1.5), 12% árbol y `oasst1`, y ancla KL sobre `WT2`. Los datos de validación (`natural_test`, `everyday`, `so_test_40`, `UiPad test` y SHA de `val_grounding_200`) se excluyeron estrictamente del entrenamiento.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text).
- Comprensión de imágenes y capturas de pantalla para grounding de elementos de interfaz (GUI grounding).
- Computer use: identificación de controles, ventanas y árboles de accesibilidad a partir de pantalla.
- Router de seguridad para acciones (diferenciación entre acciones seguras y riesgosas con pérdida de margen asimétrico).
- Segundas opiniones (`second_opinion`) y seguimiento de árboles de decisión (`tree follow-up`).
- Soporte de conversación multilenguaje según el modelo base Gemma 4 (no se detalla la lista de idiomas).
- Compatibilidad de endpoints (`endpoints_compatible` en la metadata del repositorio).
- Capacidad de audio declarada en la arquitectura base (el codificador de audio se conserva idéntico, pero se excluye de la exportación LiteRT-LM por defecto).

## Casos de uso

- **Automatización de escritorio (RPA) basada en visión**: el modelo localiza botones, campos y menús sobre capturas de pantalla reales, lo que permite construir agentes que operan aplicaciones de escritorio sin depender de selectores DOM ni APIs internas.
- **Navegación de aplicaciones de escritorio Windows y macOS**: el conjunto de entrenamiento multiplataforma (UIA→`AX*`) cubre árboles de accesibilidad de ambos sistemas, lo que lo hace apto para agentes que traducen capturas en acciones sobre la jerarquía de accesibilidad.
- **Router de seguridad en agentes**: la cabeza de decisión entrenada con margen log-odds asimétrico permite filtrar acciones potencialmente destructivas antes de ejecutarlas, con un umbral configurable de "acciones seguras" frente a "riesgosas".
- **Asistente de accesibilidad**: dado que el codificador de visión y el de texto procesan pantallas junto con el árbol de accesibilidad, el modelo puede describir y etiquetar interfaces para usuarios con discapacidad visual.
- **Despliegue en portátiles sin GPU dedicada**: la variante `.litertlm` INT4 (2,62 GiB) está pensada para inferencia en Windows con XNNPACK CPU, lo que permite ejecutar grounding de pantalla en equipos de consumo.
- **Compilación para Apple Neural Engine**: al conservar bit a bit los tensores no textuales, el checkpoint se puede pasar directamente a `ai_edge_litert_sdk_apple_coreai` para generar bundles `_coreai_4k.litertlm` que corren en el ANE de macOS.
- **Investigación en -QAT y destilación**: el pipeline de tres etapas (LoRA dual, STE QAT, self-distillation con margen) y los JSON de benchmark en `./benchmarks/` sirven como referencia reproducible para técnicas de cuantización consciente del entrenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación BF16 vs INT4 y con el modelo base):

| Modelo | Precisión | WT2 PPL ↓ | SO_40 (TP/FP/TN/FN · gap) | natural_test ↑ | everyday ↑ | ground_200 ↑ |
|---|---|---:|---:|---:|---:|---:|
| Axyndra v1.5 λ=0.75 (este repo) | BF16 | 17.567 | 20/0/20/0 (0,0% FPR, +19,88) | 29/30 (96,7%) | 10/11 (90,9%) | ver nota* |
| Axyndra v1.5 λ=0.75 (`.litertlm`) | INT4 `v280` | 19.167 (sim.) | 20/0/20/0 (0,0% FPR, +5,92) | 29/30 (96,7%) | 9/11 (81,8%) | 107/200 (53,5%) |
| Axyndra v1.4 α=0.25 INT4 | INT4 `v280` | 21.193 (sim.) | 20/2/18/0 (10% FPR, +4,05) | 23/30 (76,7%) | 10/11 (90,9%) | 103/200 (51,5%) |
| Axyndra v1.3 (λ_cat=1.0) ref | BF16 | 17.585 | 20/1/19/0 (5% FPR) | 26/30 (86,7%) | 10/11 (90,9%) | 112/200 (56,0%) |
| Kamil v1.1 (Mac CoreAI ref) | INT4 ANE | — | 85% (rec=0,85, 5% FPR) | 25/30 (83,3%) | N/R | 96/200 (48,0%) |
| Base stock `gemma-4-E2B-it-qat` | BF16 | 76.852 | 70,0% (100% FPR) | 16/30 (53,3%) | 7/11 (63,6%) | 17/200 (8,5%) |

\* Nota de protocolo: `ground_200` para v1.5 λ=0.75 se midió en vivo en INT4 compilado (53,5%); en BF16 puro se midió sobre el padre v1.3 (56,0%), no se repitió en BF16 para v1.5. Latencia medida en INT4 compilado: 284,1 ms mediana en RTX 4060 con DX12.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el repo pesa 10,2 GB en safetensors BF16 y el bundle INT4 `.litertlm` publicado aparte pesa 2,62 GiB.
- **GPU recomendadas**: RTX 4060 (medición de latencia DX12 con INT4, 284,1 ms mediana); para BF16 se recomienda al menos una GPU con capacidad de sostener el checkpoint completo en memoria, aunque no se especifica el mínimo exacto.
- **Consumer GPU**: sí es viable en GPUs de consumo en cuantización INT4 (la variante `.litertlm` y el benchmark en RTX 4060 lo confirman); en BF16 no hay dato publicado de VRAM mínima.
- **Opciones de despliegue**: PyTorch/Transformers (safetensors BF16), LiteRT-LM (Windows DX12/ML Drift GPU + XNNPACK CPU, exportación con `litert-torch`), Apple Core AI (ANE, `_coreai_4k.litertlm`), y cuantización personalizada a partir del BF16.
- **Latencia y throughput**: 284,1 ms mediana en RTX 4060 con DX12 para el benchmark `ground_200` en INT4. No hay datos de throughput agregado ni de latencia en BF16.

## Comparativa con modelos similares

| Modelo | Precisión / formato | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra Skyfall v1.5 BF16 (este) | BF16 safetensors; INT4 en `.litertlm` aparte | 4096 (export LiteRT) | WT2 PPL 17.567, SO_40 0% FPR, natural_test 96,7% | Gemma | HF (Axyndra-Research) |
| Axyndra Skyfall v1.4 | INT4 `v280` | no disponible | WT2 PPL 21.193, natural_test 76,7% | Gemma | HF (Axyndra-Research) |
| KamilPyc v1.1 (CoreAI) | INT4 ANE | no disponible | SO_40 85% rec / 5% FPR, natural_test 83,3%, ground_200 48,0% | Gemma | HF (KamilPyc) |
| Base `gemma-4-E2B-it-qat-q4_0-unquantized` | BF16 sin afinar | no disponible | WT2 PPL 76.852, SO_40 100% FPR, natural_test 53,3% | Gemma | HF (google) |

## Limitaciones y advertencias

- **Dependencia del modelo base**: hereda los sesgos, riesgo de alucinación y limitaciones de idioma del `gemma-4-E2B`, que no se detallan en la model card.
- **Cobertura de entrenamiento limitada a computer-use**: los benchmarks y el fine-tune se centran en grounding de GUI en macOS y Windows; el comportamiento fuera de ese dominio no está caracterizado.
- **Precisión en INT4**: la variante INT4 reduce ligeramente `everyday` (9/11 frente a 10/11) y el gap de SO_40 (+5,92 frente a +19,88); el BF16 debe considerarse la referencia de mayor calidad.
- **Contexto limitado en exportación**: la configuración LiteRT-LM fija 4096 tokens; textos o capturas con descripciones extensas pueden truncarse.
- **Licencia Gemma**: uso comercial sujeto a los términos de la licencia Gemma; es necesario revisar las restricciones de uso aceptable antes de producción.
- **Recuento de parámetros sin verificar**: el repositorio advierte que el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos o del nombre "E2B".
- **Ausencia de datos de idioma y benchmarks estándar**: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares; los benchmarks son propios del proyecto.
- **Re-exportación manual**: el usuario debe invocar `litert-torch export_hf` con los parámetros exactos de la model card (incluido `--gemma4_vision_token_budgets=280`) para reproducir la compatibilidad byte a byte.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5-BF16
- Variante INT4 `.litertlm`: https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5
- Aplicación upstream (PycKamil/skyfall): https://github.com/PycKamil/skyfall
- Referencia CoreAI de Kamil (v1.1): https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Modelo base LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
