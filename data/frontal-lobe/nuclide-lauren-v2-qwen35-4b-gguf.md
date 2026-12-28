# Frontal-Lobe/nuclide-lauren-v2-qwen35-4b-gguf

## Resumen

Lauren v2 es un checkpoint multimodal de Qwen3.5-4B publicado por Frontal-Lobe y distribuido en formato GGUF. Se ha construido mediante fusion de modelos (model merging) con interpolacion esferica lineal (SLERP) por filas, combinando dos especializaciones del mismo modelo base: un modelo orientado a diseno web (peso 0.15) y otro orientado a codigo 3D (peso 0.85). El proceso, denominado por el autor "Isotope Fusion" o "Calibration-Guided Evolutionary Merging", se ejecuto en CPU de portatil con menos de 350 MB de RAM pico y sin GPUs en la nube.

El checkpoint incluye pesos cuantizados a Q4_K_M (2,52 GiB) mas un proyector de vision CLIP en BF16 (644 MiB, `mmproj-Qwen3.5-4B-BF16.gguf`), lo que habilita la tarea image-text-to-text con un modelo de 4.205.751.296 parametros totales. La fusion se realizo sobre 426 tensores emparejados en Q8_0/F32 con verificacion de paridad (0 NaN, 0 Inf) y posterior recuantizacion con `llama-quantize`.

Es relevante para desarrolladores que necesitan un modelo pequeno, de licencia Apache-2.0, ejecutable en portatil, con soporte de vision y capacidades de generacion de codigo y diseno web. El autor reporta resultados propios en un banco de 6 tareas emparejadas, con 5/6 aciertos (83,3%) y una puntuacion media de 98,33, en linea con una referencia de 9B Q8_0 pero con menos de la mitad del tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; fusion SLERP por filas de 426 tensores) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (fase de fusion), Q4_K_M (distribucion), BF16 (proyector de vision CLIP) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lauren-v2-qwen35-4b-Q4_K_M.gguf`, 2,52 GiB) + `mmproj-Qwen3.5-4B-BF16.gguf` (644 MiB) |

## Arquitectura y entrenamiento

No se dispone de detalle de la arquitectura interna del modelo base Qwen3.5-4B en la informacion proporcionada. Lauren v2 no se entrena desde cero: es un merge de dos modelos especialistas derivados del mismo base Apache-2.0. La interpolacion se aplica mediante SLERP por filas sobre 426 tensores emparejados en Q8_0/F32, con pesos 0.15 para el parent A (`banyohavlusu23/Qwen3.5-4B-Web-Designer-GGUF`) y 0.85 para el parent B (`ccore/Qwen3.5-4B-3D-Coder`).

El proyector de vision se injerta desde el `mmproj-Qwen3.5-4B-BF16.gguf` nativo del base. Los pesos fusionados se verificaron con paridad 426/426 tensores y cero NaN/Inf, y se recuantizaron a Q4_K_M. No consta informacion sobre token de entrenamiento, composicion del dataset de preentrenamiento, ni sobre etapas de RLHF o DPO. El dataset citado (`Frontal-Lobe/nuclide-research-staff`) es de acompanamiento, no de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo, con enfasis declarado en codigo 3D (herencia del parent B).
- Diseno web y tareas de maquetacion (herencia del parent A, con peso menor).
- Capacidad multimodal image-text-to-text mediante el proyector CLIP BF16 incluido.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion; el modelo declara compatibilidad de endpoints (`endpoints_compatible`).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modalidad adicional: vision. No se declara soporte de audio.
- Modo de pensamiento (etiquetas think): no disponible en la informacion.

## Casos de uso

- Generacion y refactorizacion de codigo 3D en pipelines de desarrollo: el modelo hereda la especializacion del parent B (peso 0.85), lo que lo hace adecuado para generar codigo de escenas o geometria en un entorno local sin GPU de datacenter.
- Maquetacion y diseno web asistido: la mezcla con el parent A aporta capacidad para tareas de layout y estilos, util para previsualizar propuestas a partir de una imagen de referencia gracias al proyector de vision.
- Asistente de diseno visual con entrada de imagen: el modelo puede recibir una captura de interfaz o un boceto y devolver texto o codigo asociado, integrable en herramientas de prototipado.
- Entornos de desarrollo con recursos limitados: con 2,52 GiB en Q4_K_M y ejecucion via llama.cpp u Ollama, encaja en portatiles y equipos sin GPU dedicada, util para entornos air-gapped o de investigacion local.
- Evaluacion de fusiones de modelos: por su licencia Apache-2.0 y sus recibos reproducibles (`receipts/`), sirve como caso de estudio para experimentos de model merging y docencia.
- Prototipado conversacional sobre imagenes y texto: al ser compatible con endpoints y formatos GGUF estandar, puede desplegarse detras de APIs compatibles con OpenAI en entornos de prueba internos.
- Generacion de documentacion tecnica en ingles: tareas de texto general con contexto minimo, dentro del alcance de un modelo 4B.

## Benchmarks y rendimiento

El autor publica un banco emparejado propio de N = 6 tareas de diseno, copy y codigo (single-shot). Se reproduce tal cual.

| Modelo | Parametros / tamano | Tasa de exito (N = 6) | Puntuacion media | Phi_4 medio | A_tau medio | Entropia (H, nats) | Comparacion con Lauren v2 |
|---|---|---|---|---|---|---|---|
| Lauren v2 (Q4_K_M + Vision) | 4B (2,52 GiB) | 5 / 6 (83,3%) | 98,33 | 0,8151 | 1,3659 | 0,5158 | Modelo fusionado |
| nuclide-cmo (9B Q8_0, referencia) | 9B (9,8 GB) | 5 / 6 (83,3%) | 98,33 | 0,8559 | 1,3457 | 0,4085 | Empate con menos de la mitad de tamano |
| Parent B (3D-Coder Q8_0) | 4B (4,2 GiB) | 4 / 6 (66,7%) | 93,00 | 0,7865 | 1,4255 | 0,5726 | 1:0 a favor ( +5,33 pts) |
| Stock qwen3.5:4b | 4B (3,3 GB) | 3 / 6 (50,0%) | 91,17 | 0,7411 | 1,5597 | 0,7021 | +7,16 pts, 0 regresiones |
| Parent A (Web-Designer Q8_0) | 4B (4,2 GiB) | 1 / 6 (16,7%) | 67,67 | 0,8195 | 1,3895 | 0,4879 | 4:0 a favor (+30,66 pts) |

Advertencia del propio autor: con N = 6 tareas, las victorias discordantes 4:0 frente al parent A dan p = 0,125 en McNemar bilateral exacto; no hay significacion estadistica robusta. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: pesos Q4_K_M de 2,52 GiB mas proyector de vision BF16 de 644 MiB, lo que situa el minimo practico en torno a 4-6 GB de memoria considerando overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); tambien funciona en CPU.
- Cabe en consumer GPU: si, con margen amplio tras la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (via `Modelfile` o `ollama run hf.co/Frontal-Lobe/nuclide-lauren-v2-qwen35-4b-gguf`), y cualquier runtime compatible con GGUF y `mmproj`. No se menciona soporte de vLLM ni TGI en la informacion.
- Latencia y throughput: no disponible.
- Nota de despliegue: el autor indica ejecucion diaria en portatil; el proceso de fusion se hizo en CPU con menos de 350 MB de RAM pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lauren v2 (este) | 4B | no disponible | 5/6, media 98,33 (banco propio N=6) | Apache-2.0 | GGUF en HF |
| Qwen3.5-4B stock | 4B | no disponible | 3/6, media 91,17 (mismo banco) | Apache-2.0 | HF / Ollama |
| Qwen3.5-4B-3D-Coder (parent B) | 4B | no disponible | 4/6, media 93,00 (mismo banco) | Apache-2.0 | GGUF en HF |
| Qwen3.5-4B-Web-Designer (parent A) | 4B | no disponible | 1/6, media 67,67 (mismo banco) | Apache-2.0 | GGUF en HF |
| nuclide-cmo (referencia 9B) | 9B | no disponible | 5/6, media 98,33 (mismo banco) | no disponible | no disponible |

La comparativa se limita al banco propio del autor; no hay datos de benchmarks publicos para contrastar con otras familias de modelos de 4B.

## Limitaciones y advertencias

- El banco de evaluacion tiene N = 6 tareas, sin significacion estadistica; no debe tomarse como evidencia de superioridad general.
- Soporte de idiomas limitado a ingles; no se garantiza rendimiento en castellano.
- Al ser un merge de dos modelos especializados mediante SLERP con pesos asimetricos (0.15 / 0.85), puede haber degradacion en capacidades del parent A (diseno web) o en habilidades generales del base no evaluadas.
- La longitud de contexto no esta documentada; no conviene asumir ventanas largas en produccion.
- Riesgo de alucinacion: propio de modelos 4B cuantizados a Q4_K_M; la cuantizacion introduce perdida adicional respecto a Q8_0/BF16.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; verificar cumplimiento de las licencias de los modelos parent y del dataset de acompanamiento.
- El autor declara explicitamente que es un modelo de investigacion computacional de caracter consultivo (`advisory_only=True`, `clinical_action_authorized=False`, `wet_lab_validation_required=True`); no autoriza acciones clinicas ni claims de cura.
- Descargas y likes en el Hub: 0 en la fecha de consulta; el ecosistema de soporte es minimo.
- Las etiquetas `sentience_claimed=False`, `l5_agi_qualified=False` del autor reflejan un posicionamiento de investigacion, no un aval tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Frontal-Lobe/nuclide-lauren-v2-qwen35-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Parent A: https://huggingface.co/banyohavlusu23/Qwen3.5-4B-Web-Designer-GGUF
- Parent B: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Dataset de acompanamiento: https://huggingface.co/datasets/Frontal-Lobe/nuclide-research-staff
- Portal del autor: https://www.nuclide-research.com/
- Biblioteca de publicaciones: https://papers.nuclide-research.com/
- Modelo relacionado (over-refusal cure): https://huggingface.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf
- Dataset relacionado: https://huggingface.co/datasets/Frontal-Lobe/nuclide-overrefusal-cure-188
- Oferta de auditoria del autor: https://buy.nuclide-research.com/audit-sprint-offer.pdf
