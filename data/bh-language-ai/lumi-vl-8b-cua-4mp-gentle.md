# BH-Language-AI/lumi-vl-8b-cua-4mp-gentle

## Resumen

Lumi-VL-8B-CUA-4MP-Gentle es un adaptador LoRA experimental de tipo computer-use agent (CUA) y GUI grounding, desarrollado por BH-Language-AI sobre el modelo base multimodal Qwen/Qwen3.5-9B (9,41 B de parámetros, 32 capas, hidden 4096, contexto de 262k tokens, visión y texto). El adaptador se publica en formato PEFT/safetensors y ocupa 0,5 GB en el repositorio.

El modelo resuelve el problema de localizar elementos de interfaz gráfica (iconos, texto, controles) en capturas de pantalla de alta resolución y de ejecutar acciones de agente sobre ellas. En el benchmark ScreenSpot-Pro con entradas de 4 MP alcanza un 64,5 % (258/400 muestras), lo que lo sitúa como una instantánea intermedia de la línea CUA del autor.

Es relevante porque documenta de forma explícita la cadena de entrenamiento (base 2,5 % → Stage-1 39 % → Stage-2 @2MP 51,25 % → Stage-2 @4MP 64,5 %) y porque el autor lo mantiene únicamente por reproducibilidad: está superseded por `BH-Language-AI/lumi-vl-8b-cua-merged` y no se recomienda para producción. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) sobre Qwen/Qwen3.5-9B; adaptador LoRA/PEFT |
| Parametros totales | 9,41 B (modelo base); adaptador LoRA de 0,5 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k tokens (modelo base) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors/PEFT; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Etapa de entrenamiento | Stage-6, continuación "gentle": 4 MP, 150 pasos, lr 3e-6 |
| Estado | Experimental, solo para reproducibilidad |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal de 32 capas con hidden 4096 y 262k tokens de contexto que procesa imagen y texto. El adaptador LoRA se entrenó en una etapa denominada Stage-6 ("gentle continuation") con resolución de entrada de 4 MP, 150 pasos y una tasa de aprendizaje de 3e-6. El autor indica que este ajuste con lr bajo no modifica el rendimiento respecto a Stage-2 (64,5 % en ambos casos), lo que sirve como evidencia de que la degradación observada en experimentos previos se debía a un lr demasiado alto y no a los datos.

La cadena completa de entrenamiento reportada es: base 2,5 % → Stage-1 39 % → Stage-2 @2MP 51,25 % → Stage-2 @4MP 64,5 %. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable es el propio pipeline de grounding a alta resolución (4 MP) con evaluación por ítem y regla estricta de acierto (el punto predicho debe caer dentro del bounding box sin tolerancia).

## Capacidades

- GUI grounding: localización de elementos de interfaz (texto e iconos) en capturas de pantalla, con evaluación en ScreenSpot-Pro.
- Computer-use agent (CUA): ejecución de acciones sobre interfaces gráficas a partir de instrucciones en lenguaje natural.
- Comprensión multimodal: el modelo base Qwen3.5-9B procesa imagen y texto.
- Generación de texto y razonamiento heredados del modelo base.
- Soporte multilingüe: no documentado en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente multi-paso: el autor referencia evidencia de acciones firmadas mediante `gama-mandate`, pero no se detalla en esta ficha.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Automatización de tareas de escritorio: el adaptador permite localizar botones, campos y menús en capturas de 4 MP para que un agente CUA ejecute clics y entradas de texto sobre aplicaciones de escritorio.
- Testing de interfaces gráficas: integrado en pipelines de QA visual, el modelo puede identificar si un elemento esperado aparece en la pantalla y en qué coordenadas, sustituyendo aserciones basadas en selectores DOM por verificación visual.
- Asistentes de accesibilidad: interpretación de pantallas para usuarios con discapacidad visual mediante la descripción y localización de controles en interfaces complejas.
- Automatización de flujos RPA de alta resolución: en pantallas densas (paneles de control, hojas de cálculo, IDEs) el modelo opera a 4 MP, resolución en la que el autor reporta 64,5 % frente al 51,25 % a 2 MP.
- Agentes de navegador y aplicaciones web: grounding de elementos en páginas renderizadas para agentes que necesitan hacer clic en enlaces, formularios o iconos.
- Investigación en grounding: el repositorio incluye predicciones por ítem y un scorer públicos, lo que permite reproducir y comparar resultados de ScreenSpot-Pro sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ScreenSpot-Pro (400 muestras) | 4 MP | 64,5 % (258/400) |
| ScreenSpot-Pro (400 muestras), medición independiente | 4 MP | 64,25 % (257/400) |
| ScreenSpot-Pro completo (1.581 ítems), medición independiente | Resolución nativa | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro — texto (medición independiente) | Resolución nativa | 76,05 % (743/977) |
| ScreenSpot-Pro — icono (medición independiente) | Resolución nativa | 46,36 % (280/604) |
| Base Qwen3.5-9B (sin adaptador) | — | 2,5 % |
| Stage-1 | — | 39 % |
| Stage-2 @2MP | 2 MP | 51,25 % |
| Stage-2 @4MP | 4 MP | 64,5 % |

Nota: el 85,71 % (1.355/1.581) que aparece en la model card corresponde a la cascada de tres modelos (`GAMA-Cascade`), no a este adaptador. El autor publica las predicciones por ítem y la regla de evaluación (el punto debe caer dentro del bounding box sin tolerancia).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 ocupa aproximadamente 18,8 GB según la model card; el adaptador LoRA añade 0,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o más para bf16.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) en bf16 con margen ajustado; con cuantización de 8 bits o 4 bits sería viable en GPUs de 16 GB o menos, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: transformers con PEFT (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`), vLLM y TGI para servir el modelo base con el adaptador; llama.cpp/Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| Lumi-VL-8B-CUA-4MP-Gentle | 9,41 B (base) + LoRA | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Experimental, solo reproducibilidad |
| Lumi-VL-8B-CUA (Stage-2) | 9,41 B (base) + LoRA | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Producción según el autor |
| Lumi-VL-8B-CUA-Merged | 9,41 B (base) + LoRA fusionado | 262k | no disponible | Apache-2.0 | Sucesor recomendado |
| GAMA-Cascade (cascada de 3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.581 ítems) | no disponible | Sistema publicado aparte |

## Limitaciones y advertencias

- Instantánea experimental: el autor indica explícitamente que no se recomienda para producción y que está superseded por `BH-Language-AI/lumi-vl-8b-cua-merged`.
- Rendimiento desigual por tipo de elemento: en ScreenSpot-Pro, texto alcanza 76,05 % mientras que iconos solo 46,36 %, lo que limita su uso en interfaces dominadas por iconografía.
- Riesgo de alucinación en coordenadas: el grounding visual puede predecir puntos fuera del bounding box; el autor aplica una regla estricta sin tolerancia, por lo que los errores de pocos píxeles cuentan como fallo.
- Contexto e idiomas: el modelo base soporta 262k tokens, pero no hay información sobre cobertura lingüística del adaptador ni sobre su comportamiento en idiomas distintos del inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un adaptador sobre Qwen3.5-9B conviene verificar la licencia del modelo base en su repositorio.
- Mirroring: el autor advierte de que espejos en GitCode, CSDN y similares no se actualizan; la versión oficial es la de Hugging Face.
- Reproducibilidad: la model card menciona una corrección del tokenizer fechada el 2026-12-05 que puede no estar reflejada en espejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-gentle
- Sucesor recomendado: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Modelo de producción (Stage-2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por ítem (nativo 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por ítem (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Benchmark y scorer CUA: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
