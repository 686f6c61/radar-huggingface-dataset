# Bizuayeu/GLM-5.4-TFQ6-3.2bpw-A8

## Resumen

GLM-5.4-TFQ6-3.2bpw-A8 es una cuantización del modelo abierto GLM-5.4 de zai-org, publicada por el usuario Bizuayeu. La ficha reduce el espacio de pesos de los expertos enrutados mediante el formato TFP6 de TFQ (TFQ v6) hasta una media de 3,2 bits por peso, mientras que el resto de los componentes se copian sin cambios desde la versión MXFP8 oficial de zai-org. El resultado ocupa 303 GiB en disco y está pensado para ejecutarse en tres máquinas con 128 GB de memoria (tres NVIDIA GB10), con 105 GiB de pesos y buffers por nodo.

El modelo conserva la arquitectura MoE con bucle de capas (glm_loop) del original: las capas 26 a 53 se ejecutan dos veces por token, lo que motiva que el autor concentre más bits en esas capas (4,0 bits) y aplique 2,5-3,0 bits a los expertos menos utilizados del resto. La ventana de contexto completa declarada es de 1.048.576 tokens, con una caché destinada a operar a 4,5 bits por valor.

Su relevancia es doble: por un lado, permite desplegar un modelo de razonamiento de gran tamaño en hardware de escritorio de gama alta (DGX Spark) en lugar de clústeres con H100 o B200; por otro, advierte de que ningún motor publicado abre todavía el formato, por lo que su uso real exige una rama específica de TensorFold. La licencia es la propia glm-5.4-license, no una licencia estándar abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (glm_loop): 78 capas más capa MTP; 256 expertos enrutados por capa más experto compartido |
| Parámetros totales | 19.546.452.994 (metadatos del Hub; el recuento de pesos completos no coincide con el volumen de un MoE de este tamaño, dato a verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto completo declarado) |
| Tipos de cuantización | TFQ v6 (TFP6): expertos a 3,2 bits de media (2,5 / 3,0 / 4,0 bits por capa), experto compartido a 4,0 bits, o_proj a 6,0 bits; resto en MXFP8; caché pensada a 4,5 bits por valor |
| Idiomas soportados | en, zh (el autor reporta también pruebas cualitativas en japonés y código Zig) |
| Licencia | glm-5.4-license (etiqueta `other`, no comercial estándar; consultar términos) |
| Formato de pesos | safetensors (no expertos, MXFP8) y `.tffp6` (TFQ v6) para expertos y `o_proj`; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 emplea una arquitectura MoE con un mecanismo de bucle: las capas 26 a 53 se aplican dos veces por token, de modo que un error de cuantización en esas capas se acumula por duplicado. El autor lo tiene en cuenta en la distribución de bits: las capas del bucle reciben 4,0 bits para los 256 expertos (SNR de peso 23,1 dB), mientras que las capas 3-25 y 54-77 dividen sus expertos en dos grupos según su frecuencia de selección, con 3,0 bits para los 128 más elegidos (17,1-17,3 dB) y 2,5 bits para los 128 menos elegidos (14,1-14,3 dB). La capa MTP (78) queda también a 2,5 bits. Los expertos de 2,5 bits de las capas 3 a 77 representaron el 12 % de las selecciones en los textos de calibración.

No hubo entrenamiento adicional ni calibración con datos externos: el conversor solo inspecciona los pesos y la frecuencia de expertos se contabilizó sobre cuatro textos (código Zig, WikiText-2 en inglés, prosa japonesa y una tabla sintética con preguntas). El resto de componentes (atención, tres primeras capas, expertos compartidos, routers, embeddings, torre de visión y capa MTP) proceden sin modificar de la release MXFP8 de zai-org. Se incluye además una proyección de salida de atención (`o_proj`) en TFQ v6 a 6,0 bits para los 78 primeros niveles, utilizable opcionalmente por motores que la soporten. El modelo incluye una capa MTP que actúa como borrador especulativo, activada por defecto.

## Capacidades

- Generación de texto conversacional con plantilla de chat heredada de zai-org.
- Razonamiento en inglés y chino; el autor reporta además buen comportamiento cualitativo en japonés y código Zig.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada; al conservar config, tokenizer y plantilla del base, lo esperable es que mantenga las capacidades del original, pero no se documenta.
- Modo agente y razonamiento multi-paso: no documentado de forma explícita en esta ficha.
- Visión: el repositorio incluye la torre de visión de zai-org en los safetensors no-expertos, por lo que la capacidad multimodal subyacente está presente, aunque la ficha se etiqueta como `text-generation`.
- Decodificación especulativa integrada mediante la capa MTP del modelo (2,72 tokens por paso medidos en modo greedy).
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto y una caché diseñada para 4,5 bits por valor, el modelo puede mantener conversaciones largas con historial extenso en un solo despliegue de tres GB10.
- Generación y revisión de código a gran escala: el autor muestra un KL de 0,0193 y coincidencia del 96,4 % en el token más probable sobre código Zig, lo que indica que la cuantización degrada poco el modo de código.
- Asistente para documentación técnica bilingüe inglés-chino: los idiomas declarados son en y zh, y la pérdida en chino/japonés es contenida (KL 0,0406 en prosa japonesa), adecuado para equipos con documentación en ambos idiomas.
- Despliegue en hardware de escritorio de gama alta: 105 GiB por nodo en tres GB10 (DGX Spark) permite ejecutar un MoE grande sin GPU de centro de datos, útil para prototipos y entornos con restricciones de nube.
- Procesamiento de documentos largos con recuperación: la ventana de ~1M tokens permite ingerir contratos, expedientes o libros completos y formular preguntas sobre ellos, si bien el rendimiento en contextos largos decrece (9,8 tok/s de décodificación a 32.000 tokens).
- Pipelines de generación especulativa interna: la capa MTP incluida ofrece borradores nativos, lo que permite servir en streaming con mayor velocidad (14,2 tok/s en chats cortos) sin un modelo drafter externo.
- Evaluación de técnicas de cuantización: como artefacto de investigación, el repo documenta KL, NLL y SNR por capa, y sirve para estudiar el impacto de cuantizar selectivamente capas repetidas en arquitecturas en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente aporta métricas de fidelidad frente a la versión BF16 de referencia:

| Texto | Tomas | KL | Mismo mejor token | NLL (este repo) | NLL (BF16) |
|---|---|---|---|---|---|
| Código Zig | 4.095 | 0,0193 | 96,4 % | 0,6315 | 0,6283 |
| Inglés, WikiText-2 | 4.095 | 0,1147 | 93,3 % | 0,3364 | 0,2475 |
| Prosa japonesa | 4.095 | 0,0406 | 91,2 % | 1,4323 | 1,4357 |
| Tabla sintética + preguntas | 3.873 | 0,0092 | 78,0 % | 1,3566 | 1,3463 |
| Media (16.158 filas) | — | 0,046 | — | — | — |

Rendimiento medido en una conversación simultánea, tres NVIDIA GB10, caché BF16 y sin borradores:

| Prompt | Velocidad de prompt | Decodificación |
|---|---|---|
| 2.000 tokens | 224 tok/s | 10,2 tok/s |
| 32.000 tokens | 196 tok/s | 9,8 tok/s |
| Chats cortos con MTP activo (greedy) | — | 14,2 tok/s (2,72 tokens por paso) |

## Requisitos de hardware

- VRAM/RAM estimada: 105 GiB de pesos y buffers por máquina en un despliegue de tres NVIDIA GB10; 107 GiB si se activa la capa MTP. El repo ocupa 325,7 GB en disco (303 GiB netos según el autor).
- GPU recomendadas: tres NVIDIA GB10 (DGX Spark o equivalentes) unidas por sus puertos rápidos, que es el escenario validado por el autor. No hay datos para A100, H100, B200 ni configuraciones de una sola GPU.
- GPU de consumo: 105 GiB por nodo excede la memoria de cualquier GPU de consumo (RTX 4090: 24 GB; RTX 5090: 32 GB). No cabe en una GPU de consumo ni en un Mac con memoria unificada estándar salvo configuraciones extremas no documentadas.
- Motores de despliegue: ningún motor publicado abre todavía el formato. Requiere una rama de desarrollo de TensorFold (`glm54-loop-mxfp8-tfq6`, con cambios de la rama `glm54-pack` de @ajensenwaud). vLLM, TGI, llama.cpp y Ollama no la soportan según la información disponible. El PR #12376 de TensorFold llevará el soporte de los ficheros `o_proj_Lxx.tffp6` a `main`.
- Latencia y throughput: prompt a 196-224 tok/s y decodificación a ~10 tok/s en el escenario GB10 ×3; con MTP activo, 14,2 tok/s en greedy sobre chats cortos.
- Requisito de disco: verificación con `sha256sum -c SHA256SUMS`; es necesario el mismo conjunto de ficheros en las tres máquinas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-TFQ6-3.2bpw-A8 (esta ficha) | 19,5B según metadatos del Hub (MoE con bucle) | 1.048.576 | TFQ v6 / MXFP8 | glm-5.4-license | Requiere TensorFold rama dev |
| zai-org/GLM-5.4 (MXFP8) | Mismos que el base | 1.048.576 (según la ficha) | MXFP8 | glm-5.4-license | Motor oficial de zai-org; más pesado |
| zai-org/GLM-5.4 (BF16) | Base completo | 1.048.576 (según la ficha) | BF16 | glm-5.4-license | Referencia de calidad; inabordable en GB10 ×3 |
| Alternativas de otros proveedores MoE de ~1M de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmark del base ni de terceros en la información proporcionada para establecer comparativas de calidad numéricas.

## Limitaciones y advertencias

- Licencia: glm-5.4-license (etiqueta `other`). Es imprescindible revisar los términos antes de uso comercial; no es una licencia estándar permisiva como Apache 2.0 o MIT.
- Soporte de motores: no hay motores publicados que carguen el formato de forma oficial; el despliegue exige una rama de TensorFold concreta y una configuración de tres GB10. El mantenimiento y la estabilidad de esa rama no están garantizados.
- Alucinación y degradación: la cuantización a 2,5 bits en los expertos menos usados puede degradar textos sensibles. El autor señala el inglés como punto débil (NLL sube de 0,2475 a 0,3364 en WikiText-2), probablemente por sobreajuste del base a ese corpus.
- Fidelidad medida en calibración: los cuatro textos usados para elegir los expertos son los mismos sobre los que se mide el KL; las pérdidas en datos no vistos pueden ser algo mayores.
- El propio modelo amplifica el error de redondeo: los pesos BF16 en float32 y float64 difieren con KL 0,0097, lo que da contexto al KL de 0,046 frente a BF16.
- Idiomas: solo inglés y chino declarados oficialmente; japonés aparece como prueba anecdótica, no como idioma soportado.
- Contexto largo: el rendimiento de decodificación cae a 9,8 tok/s con 32.000 tokens; el contexto máximo de 1M no se ha validado en throughput en la información disponible.
- No hay pruebas de tool calling, agentes, multimodalidad ni razonamiento formal en la ficha; la torre de visión está presente en los pesos pero no se declara su uso.
- MMFP8 de o_proj y los ficheros `.tffp6` de proyección: los motores que no los lean simplemente los ignoran; cada máquina debe tener el mismo conjunto de ficheros para consistencia numérica.
- El tag `mxfp8` y la referencia `glm_loop` provienen del modelo base; no describen el formato completo del repo (que mezcla safetensors MXFP8 y `.tffp6`).

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.4-TFQ6-3.2bpw-A8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Rama de ejecución TensorFold: https://github.com/Bizuayeu/TensorFold/tree/glm54-loop-mxfp8-tfq6
- Referencia de inferencia BF16 en numpy: https://github.com/Bizuayeu/TensorFold/tree/glm54-reference
- Pull request de soporte de o_proj TFQ: https://github.com/ashhart/TensorFold/pull/12376
- Rama de forward del bucle: https://github.com/ajensenwaud/TensorFold (rama `glm54-pack`)
