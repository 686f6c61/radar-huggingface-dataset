# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B es un modelo multimodal (visión-lenguaje) de 8,8 mil millones de parámetros desarrollado por Microsoft, orientado a la generación de artefactos visuales ricos en información (diapositivas, pósters, paneles, informes) en forma de HTML/CSS estructurado, editable y verificable. Parte de Qwen3-VL-8B-Instruct y se entrena con SFT de arranque en frío seguida de GDPO con siete canales de recompensa, supervisión estructurada en grafo y recompensas multimodales desacopladas.

Esta ficha corresponde a la conversión a MLX en precisión completa bf16 publicada por divinetribe, que conserva intacta la torre de visión para ejecutar el modelo nativamente en Apple Silicon a través de mlx-vlm. El repositorio ocupa 17,5 GB repartidos en cuatro shards y 750 tensores, sin cuantización. El proyecto incluye además variantes de 8 bits y 4 bits en repositorios separados.

Su relevancia radica en que un modelo de 8B obtiene mejores puntuaciones en la evaluación propia del autor (Overall 82,94) que modelos frontera mucho más grandes referenciados en la misma tabla. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (sin cuantizar en este repo); variantes 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16), 750 tensores, 4 shards |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3VLForConditionalGeneration`, con una torre de visión `qwen3_vl` que alimenta un decodificador `qwen3_vl_text`. El checkpoint original de Microsoft parte de Qwen3-VL-8B-Instruct y se entrena mediante SFT de arranque en frío seguida de aprendizaje por refuerzo GDPO con siete canales de recompensa. La innovación técnica clave es la separación entre requisitos semánticos y cues visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas (`Decoupled Cross-Modal Rewards`).

La conversión a MLX bf16 realizada por divinetribe no introduce cambios en los pesos ni en la calidad: reproduce exactamente los pesos bf16 del checkpoint original, manteniendo intacta la torre de visión para que el modelo pueda leer diseños y capturas de pantalla y generar HTML/CSS. El número de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Generación de artefactos visuales en HTML/CSS: diapositivas, pósters, paneles e informes estructurados y editables.
- Comprensión de imágenes y capturas de diseño para reconstruirlas como código.
- Generación de texto y conversación multi-turno.
- Generación de código y razonamiento.
- Capacidad de visión verificada en pruebas cualitativas (por ejemplo, evaluación de poses anatómicas en capturas de vídeo).
- Modo solo texto disponible (`num_images=0` en mlx-vlm).
- Tool calling y function calling: no disponible en la información proporcionada.
- Pensamiento multi-paso o agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: dado un diseño o screenshot, el modelo devuelve un único archivo HTML/CSS editable, útil para prototipado rápido desde referencias visuales.
- Generación automática de diapositivas y pósters: con prompts textuales y datos estructurados, produce HTML/CSS con layout y estilo aplicados, apto para pipelines de informes.
- Paneles de datos (*dashboards*) generados a partir de tablas o descripciones: el modelo crea un artefacto verificable para incrustar en aplicaciones web.
- Control de calidad visual en aplicaciones en tiempo real: el ejemplo del autor muestra evaluación de poses humanas en capturas de vídeo para detectar articulaciones incorrectas o miembros extra.
- Integración en flujos de desarrollo de macOS: al ser pesos MLX, se ejecuta localmente con mlx-vlm en Apple Silicon y permite generación de código y HTML sin enviar datos sensibles a un servicio externo.
- Accesibilidad y documentación visual: toma una imagen y produce el HTML/CSS y el texto alternativo correspondiente, útil para catalogar activos gráficos.
- Automatización de informes con contenido mixto: el modelo combina lectura de capturas con generación de código y texto en la misma llamada debido a su naturaleza multimodal.

## Benchmarks y rendimiento

Los datos provienen de la evaluación propia de AesCode en el paper (arXiv:2610.18860): 300 prompts de infografía puntuados en una pista programática `Rule` (Text, Bound, Chart) y una lista `Visual` (Content, Layout, Style), con `Overall` como media, promediado sobre tres generaciones sin selección.

| Modelo | Overall | Rule | Visual | Contexto | Parámetros |
|---|---|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | +31,1 frente a Qwen3-VL-8B de referencia | no disponible | 8,8B |
| GPT-5.5 (referencia, condición) | 81,28 | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 4.8 (referencia, condición) | 80,39 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Inferencia en bf16: el repositorio ocupa 17,5 GB en disco; la memoria unificada requerida en Apple Silicon debe superar ese tamaño holgadamente, orientado a equipos de gama alta (por ejemplo, Mac con más de 32 GB de memoria unificada). No hay cifra oficial de VRAM publicada.
- Variante 8-bit: aproximadamente la mitad del tamaño, pensada para equipos de 16 GB.
- Variante 4-bit: el tamaño más pequeño, pensada para equipos de 8 GB.
- GPU NVIDIA: no aplica directamente a esta conversión MLX, que está dirigida a Apple Silicon; para el checkpoint original de Microsoft no se especifican GPU recomendadas en la información disponible.
- Opciones de despliegue: esta conversión está diseñada para `mlx-vlm` (Python). Soporte para vLLM, llama.cpp, Ollama o TGI en estos pesos MLX: no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (esta conversión MLX) | 8,8B | no disponible | 82,94 | Apache-2.0 | Hugging Face (divinetribe) |
| AesCode-8B original (microsoft) | no disponible | no disponible | 82,94 | Apache-2.0 | Hugging Face (microsoft) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) |
| GPT-5.5 (referencia del paper) | no disponible | no disponible | 81,28 | propietaria | no pública |

La ventaja diferencial de esta conversión frente al checkpoint original es la ejecución nativa en Apple Silicon mediante MLX; frente a Qwen3-VL-8B-Instruct, la mejora visual reportada es de 31,1 puntos en la pista Visual.

## Limitaciones y advertencias

- Riesgo de alucinación: como en todo modelo generativo, puede inventar elementos, atributos o estructuras que no estén en la imagen o el prompt; las evaluaciones del autor muestran un caso real e imperfecto de lectura visual (manos situadas a la cintura en lugar de una guardia completa).
- Sesgos conocidos: no hay datos publicados sobre sesgos en la información disponible.
- Limitaciones de idioma: no se especifican los idiomas soportados; el ejemplo y la documentación están en inglés, lo que puede afectar a la calidad en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; la conversión a MLX reempaqueta pesos de Microsoft y Qwen por lo que las obligaciones de ambos upstream aplican.
- Dependencia de plataforma: estos pesos son de MLX y no funcionan en GPU NVIDIA ni en CPU convencional; para otros entornos hay que usar el checkpoint original de Microsoft o las variantes cuantizadas.
- Documentación incompleta: no se publican longitud de contexto, idiomas, benchmarks generales ni requisitos exactos de VRAM, lo que dificulta la planificación en producción.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Página del proyecto AesCode: https://microsoft.github.io/AesCode/
- Código del proyecto AesCode: https://github.com/microsoft/AesCode
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp/claude-code-local
