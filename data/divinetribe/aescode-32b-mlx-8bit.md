# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generacion de codigo estetico: recibe una captura de pantalla y escribe el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe en Hugging Face como build derivada del modelo original de Microsoft.

La particularidad de esta build es que solo se cuantiza a 8 bits la torre de lenguaje, mientras que los 351 tensores de la torre de vision se mantienen en bfloat16, de modo que la ruta de imagen conserva su calidad. El resultado ocupa aproximadamente 34-36 GB en disco, alrededor de la mitad que la variante bf16, y se ejecuta con mlx-vlm de forma local y sin conexion en un Mac con chip de la serie M.

Es relevante para desarrolladores que quieran evaluar inferencia multimodal privada en hardware de Apple: permite probar un modelo de 32B de vision-lenguaje orientado a generacion de interfaz sin depender de API en la nube ni de GPUs dedicadas. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje, backbone Qwen3-VL-32B-Instruct) |
| Parametros totales | 32B segun la nomenclatura del modelo base (recuento sin verificar; no inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje (MLX); torre de vision en bfloat16; existen variantes bf16 y 4-bit en la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 36.0 GB, ~34 GB en disco segun la model card |

## Arquitectura y entrenamiento

El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct con arquitectura Qwen3VLForConditionalGeneration: una torre de vision acoplada a una torre de lenguaje de 32B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el paper citado por el autor se titula "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards", lo que sugiere el uso de recompensas multimodales desacopladas como senal de entrenamiento, pero la ficha no aporta detalles adicionales.

Esta build de divinetribe no reentrena el modelo: aplica cuantizacion MLX de 8 bits a la torre de lenguaje y conserva los 351 tensores vision_tower.* en bfloat16, junto con vision_config y las configuraciones del procesador. Segun el autor, cada tamano de la familia pasa una prueba de vision antes de publicarse: se introduce una captura real de una pagina de producto y se pide una auditoria SEO, de marketing y de accesibilidad mas texto alternativo para imagenes; la build 8-bit paso esa prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla: recreacion de slides, posters, dashboards y paginas de producto.
- Comprension de imagen y texto (pipeline image-text-to-text) con la torre de vision intacta en bf16.
- Auditoria de paginas a partir de captura: SEO, marketing, accesibilidad y generacion de textos alternativos para imagenes.
- Generacion de texto conversacional en ingles.
- Capacidad de codigo general heredada del backbone Qwen3-VL-32B-Instruct.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta language.

## Casos de uso

- Recreacion de interfaces desde capturas: se introduce una captura de un mockup o de una pagina existente y el modelo devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido de frontend.
- Auditoria de accesibilidad y SEO sobre paginas renderizadas: el modelo lee los elementos visibles (titulares, botones, badges) y genera recomendaciones y textos alternativos; la propia model card documenta este flujo sobre una pagina de producto real.
- Generacion de slides y posters: a partir de una imagen de referencia, produce el marcado necesario para reconstruir la composicion, adecuado para equipos de marketing que iteran disenos.
- Reconstruccion de dashboards: convertir capturas de paneles de datos en plantillas HTML/CSS reutilizables para documentacion o demos.
- Flujos de desarrollo locales y privados en Mac: integracion con herramientas tipo CLI de asistente de codigo en local (el autor menciona Claude Code Local), sin API ni telemetria, para equipos con requisitos de confidencialidad.
- Evaluacion comparativa de modelos multimodales en Apple Silicon: la variante 8-bit permite probar el comportamiento del modelo en maquinas con menos memoria que las necesarias para la build bf16.

## Benchmarks y rendimiento

Los unicos resultados disponibles provienen del paper y la model card de microsoft/AesCode-32B, sobre un benchmark de 300 muestras de tipo infografia puntuadas en correccion de instrucciones y calidad visual. Son numeros del modelo original, no reevaluaciones de esta cuantizacion MLX de 8 bits.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos de esta build MLX-8bit en la informacion disponible. El autor afirma que la build paso su prueba interna de vision, pero no publica metricas cuantitativas de esa prueba.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 36.0 GB y la model card indica ~34 GB en disco; se necesita un Mac con memoria unificada suficiente para cargar esos pesos mas el overhead de inferencia (no se especifica la cifra exacta).
- GPU recomendadas: chips de Apple Silicon de la serie M con memoria unificada amplia; el modelo esta pensado para mlx-vlm, no para GPUs NVIDIA.
- Cabe en GPU consumer: si, en Macs de gama alta con memoria unificada suficiente; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (comando python -m mlx_vlm.generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit | 32B (sin verificar) | no disponible | no medido en esta build; base: 85.89 overall | Apache 2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 overall / 77.44 visual | Apache 2.0 | Hugging Face |
| AesCode-32B-MLX-bf16 | 32B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX (calidad completa) |
| AesCode-32B-MLX-4bit | 32B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX (cuarto de tamano) |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 overall con referencia | Apache 2.0 | Hugging Face |

Las comparaciones con Claude Opus 4.8 y GPT-5.5 aparecen en el benchmark del paper, pero son modelos propietarios sin datos de parametros ni contexto en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 8 bits reduce precision y tamano, pero no anade conocimiento ni garantiza correccion; el autor lo advierte explicitamente.
- El modelo esta etiquetado solo para ingles; el rendimiento en castellano no esta documentado.
- Los benchmarks disponibles corresponden al modelo original microsoft/AesCode-32B, no a esta build cuantizada; no hay evaluacion independiente de la version MLX-8bit.
- Sesgos conocidos: no disponible.
- Riesgo de alulcinacion en contenido generado: no cuantificado en la informacion disponible; aplican las cautelas habituales de generacion de codigo e interfaces a partir de imagenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3-VL y del modelo base de Microsoft antes de desplegar en produccion.
- Dependencia de hardware Apple Silicon y de mlx-vlm: no es portable directamente a entornos CUDA ni a servidores convencionales sin reconversion.
- El recuento de parametros no esta verificado por Hugging Face; no debe usarse para inferir el tamano de pesos ni los requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio del autor: https://github.com/nicedreamzapp
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pagina del autor: https://nicedreamzwholesale.com/software/huggingface/
