# miniminiminimin/Qwen4-35B-A3B-GSQ-IQ3_XXS-KO-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-IQ3_XXS-KO-Basalt es un paquete de pesos en formato Basalt, publicado por el usuario miniminiminimin, que empaqueta una variante del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales con 3.000 millones activos) cuantizada a IQ3_XXS y ajustada para generar texto en coreano en una unica GPU de 16 GB. No es un modelo entrenado desde cero: es una fusión de pesos que combina el GGUF GSQ-RCO de ISTA-DASLab, una LoRA de corrección de mezcla multilingüe de LPFchan fusionada en la capa de salida, y secciones de visión y MTP del pack Heretic-v3-KO-Gate de pbomaster, ademas del drafter DFlash2 de RadixArk.

El problema que resuelve es concreto: servir un modelo Qwen4 de 35B en una tarjeta consumer de 16 GB (RTX 5060 Ti) manteniendo calidad aceptable en coreano y acelerando la decodificación mediante decodificación especulativa. Para ello incluye dos drafters alternativos (DFlash2 y MTP) y un parche de motor que permite leer tensores `attn_k`/`attn_v` en BF16, algo que la versión oficial de Basalt v0.7.1 no soporta.

Es relevante para quienes despliegan modelos grandes en hardware limitado y necesitan inferencia local rápida en coreano, con soporte de imagen-texto y contexto muy largo (hasta 1.048.576 tokens según el autor). El paquete es Apache-2.0, al igual que todas sus fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con secciones de visión y MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens maximos; ~890.000 estimados por conversacion en este pack |
| Tipos de cuantizacion | IQ3_XXS (cuerpo), Q8_0 (capa de salida), BF16 (attn_k/attn_v), Q6_K (origen de salida) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (parche del motor: MIT) |
| Formato de pesos | Basalt (.basalt), 40,98 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Este paquete no entrena: parte del GGUF IQ3_XXS de ISTA-DASLab (GSQ-RCO), conserva expertos, capas densas, atención y tokenizador sin cambios, y mantiene `attn_k` y `attn_v` en BF16. Sobre esa base fusiona la LoRA Multilingual-Fix v3.2 de LPFchan en la capa de salida (operación `W + B·A`, recuantizada a Q8_0) para reducir la mezcla de caracteres extranjeros en coreano.

Ademas incorpora, copiadas byte a byte, las secciones MTP y de visión del pack Heretic-v3-KO-Gate (un modelo con menor tendencia al rechazo), y adjunta el drafter DFlash2 de RadixArk mediante el conversor de Basalt. La decodificación especulativa se apoya en esos drafters: el cuerpo principal valida las propuestas. El autor reporta una fidelidad de fusión de la LoRA muy alta frente a llama.cpp `--lora`: divergencia KL de 0,000047 y 99,6% de coincidencia en el primer token.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Generación de código (medida a 166–187 tok/s con DFlash2 en RTX 5060 Ti).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado de la sección de visión del pack Heretic.
- Llamada a herramientas (tool calling), con comportamiento sensible al drafter en entradas ambiguas.
- Decodificación especulativa con dos drafters intercambiables (DFlash2 por defecto, MTP con `--drafter mtp`).
- Contexto largo: recuperación verificada de una frase oculta en un documento de 149.932 tokens.
- Capacidades multilingües limitadas a coreano e inglés según la model card.

## Casos de uso

- Asistencia jurídica en coreano: el autor midió generación de frases legales a 99–150 tok/s con DFlash2; el modelo sirve para redactar y resumir documentos legales con contexto largo.
- Análisis de documentos extensos: con hasta ~890.000 tokens estimados por conversación y recuperación verificada en documentos de ~150.000 tokens, es adecuado para revisar contratos o expedientes completos.
- Generación de código en local: a 166–187 tok/s en una RTX 5060 Ti, permite iterar en un IDE sin depender de la nube.
- Despliegue en hardware consumer: cabe en 16 GB de VRAM (12,7 GiB GPU + 1,4 GiB RAM en la prueba del autor), lo que habilita inferencia privada en estaciones de trabajo modestas.
- Procesamiento imagen-texto: al conservar la sección de visión, puede describir o extraer información de imágenes junto con texto.
- Servicio multiusuario ligero: con `--max-running 4` el autor midió 164 tok/s agregados con DFlash2, útil para pequeños equipos.
- Automatización con herramientas: soporta tool calling para pipelines de agentes, recomendando `tool_choice: "required"` en la primera petición cuando la llamada es obligatoria.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (RTX 5060 Ti 16 GB, RAM 32 GB, Windows 11):

| Metrica | DFlash2 | MTP | Sin drafter |
|---|---:|---:|---:|
| Código (tok/s, 1 petición) | 166–187 | 123 | 84 |
| Frases legales en coreano (tok/s) | 99–150 | 103–116 | no disponible |
| 4 peticiones simultaneas (tok/s agregados) | 164 | 158 | no disponible |
| Lectura de documento largo (tok/s) | 3.735 | no disponible | no disponible |
| Generación tras documento largo (tok/s) | 115 | no disponible | no disponible |

| Metrica de calidad | Valor |
|---|---|
| Divergencia KL vs llama.cpp `--lora` | 0,000047 |
| Coincidencia de primer token | 99,6% |
| Mezcla de caracteres extranjeros (16 preguntas × 300 tokens) | 17 antes de la LoRA; 0 con MTP; 1 con DFlash2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 12,7 GiB en GPU + 1,4 GiB en RAM medidos con el pack cargado.
- GPU probada: RTX 5060 Ti 16 GB (sm_120). Basalt requiere arquitectura RTX 50 (sm_120).
- Cabe en GPU consumer de 16 GB; no se documenta comportamiento en tarjetas de 12 GB o menos.
- Tiempo de carga: aproximadamente 15 segundos.
- Despliegue: exclusivamente mediante Basalt v0.7.1 con el parche `engine/basalt-0.7.1-bf16-attn-kv.patch`; build verificado en Windows (MSVC 2022, CUDA 13.1), Linux no confirmado.
- Comando de servicio: `basalt serve --model ... --kv int8 --max-context 32768 --max-running 4`.
- Throughput: 166–187 tok/s en código con DFlash2; 164 tok/s agregados con 4 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B IQ3_XXS KO Basalt) | 35B totales / 3B activos | 1.048.576 | 166–187 tok/s en código (RTX 5060 Ti) | Apache-2.0 | Hugging Face, formato Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt | 35B / 3B | no disponible | no disponible | Apache-2.0 | Hugging Face, Basalt |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base no ha sido entrenado por el autor del pack; los sesgos heredados de Qwen4-35B-A3B y de las fuentes no están documentados.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a coreano e inglés; no se garantiza calidad en castellano.
- Tool calling ambiguo: en entradas con empate cercano, MTP responde en texto y DFlash2 llama a la herramienta; usar `tool_choice: "required"` cuando la llamada sea obligatoria.
- Requiere un parche no oficial del motor Basalt; la build solo se verificó en Windows con MSVC 2022 y CUDA 13.1, no en Linux.
- Dependencia de GPU RTX 50 (sm_120); no funciona en generaciones anteriores sin confirmación.
- El autor reportó un bloqueo de 60 segundos con reinicio automático del motor bajo presión de RAM (12 GB de swap).
- Contexto máximo de 1.048.576 tokens declarado, pero la estimación de ~890.000 tokens por conversación no se verificó llenándolo.
- Licencia Apache-2.0 permite uso comercial, pero el parche del motor es MIT y debe respetarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/miniminiminimin/Qwen4-35B-A3B-GSQ-IQ3_XXS-KO-Basalt
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Pack Heretic KO-Gate: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
