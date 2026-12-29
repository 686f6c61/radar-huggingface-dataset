# 1bit-MONSTER/Zamba2-VL-2.7B-GGUF

## Resumen
Zamba2-VL-2.7B-GGUF es la conversion a formato GGUF (cuantizacion Q8_0 para el modelo de lenguaje y F16 para el torre de vision) del modelo multimodal Zyphra/Zamba2-VL-2.7B, publicada por el proyecto 1bit-MONSTER el 26 de septiembre de 2026 y actualizada el 28 de diciembre de 2026. Se trata de un modelo conversacional que combina el lenguaje Zamba2 (arquitectura hibrida Mamba/transformer) con un torre de vision basada en Qwen2.5-VL, permitiendo procesar texto e imagenes en una misma ventana de contexto.

Su relevancia practica radica en que facilita el despliegue local del modelo multimodal en hardware de consumo o en dispositivos como AMD Strix Halo, mediante el motor 1bit o el fork de llama.cpp del mismo proyecto. La cuantizacion Q8_0 mantiene una fidelidad alta frente a la referencia BF16 (KLD medio de 0.001116 y 97.623 % de coincidencia top-1), lo que permite ejecutar el modelo en CPU o GPU sin renunciar significativamente a la calidad.

El repositorio ocupa 5.4 GB y contiene dos archivos GGUF: el modelo de lenguaje y el proyecto multimodal de vision. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Zamba2 (lenguaje) + Qwen2.5-VL (torre de vision) |
| Parametros totales | 3.828.645.280 (metadatos del Hub; el nombre comercial indica 2.7B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de vision, mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: modelo de lenguaje y mmproj) |

## Arquitectura y entrenamiento
El modelo combina dos componentes: el modelo de lenguaje Zamba2 de Zyphra, con arquitectura hibrida Mamba (capa mamba2 y bloques transformer con sharing de parametros, segun la familia Zamba2), y un torre de vision Qwen2.5-VL. El convertidor e integracion han sido desarrollados por 1bit-MONSTER en su fork de llama.cpp (PRs #16 y #17), incluyendo una plantilla de chat que ubica las imagenes del mismo modo que el modelo original de Zyphra.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el uso de RLHF o DPO. La model card solo documenta el proceso de cuantizacion a GGUF y la validacion de las embeddings de vision frente a transformers (coseno por token de 0.99989 en CPU y 0.99944 en Vulkan).

## Capacidades
- Generacion de texto y conversacion multi-turno (tag conversacional en el Hub).
- Comprension de imagenes mediante el torre de vision Qwen2.5-VL: descripcion de contenido, identificacion de formas y lectura basica de texto en imagenes (verificado con una imagen sintetica con un cuadrado rojo, un circulo azul y el texto "HELLO 42").
- Razonamiento multimodal: el modelo combina texto e imagen en la misma peticion.
- Inferencia local via el motor 1bit (comando `1bit serve`) o via llama.cpp (necesario `--jinja` para usar la plantilla de chat embebida).
- Endpoints compatibles con la API de servidores locales (tag `endpoints_compatible`).
- No hay informacion sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, capacidades matematicas o de codigo, ni idiomas soportados en la informacion disponible.

## Casos de uso
- Analisis de imagenes en local: el modelo puede procesar una imagen y emitir una descripcion textual o responder preguntas sobre su contenido, ejecutandose en CPU o GPU de consumo gracias a la cuantizacion Q8_0. Adecuado cuando no se puede enviar material confidencial a servicios en la nube.
- Asistente de escritorio con vision: integrar el modelo en una aplicacion que reciba capturas de pantalla y genere resumenes o explicaciones del contenido; el torre de vision identifica formas y texto basico.
- Documentacion tecnica a partir de capturas: describir diagramas, bocetos o esquemas sencillos contenidos en imagenes, generando texto asociado en espanol si el modelo lo soporta (idiomas no confirmados).
- Prototipado e investigacion de arquitecturas hibridas: usar el modelo como referencia para estudiar la combinacion Zamba2 + Qwen2.5-VL y validar pipelines de cuantizacion GGUF en local.
- Evaluacion de inferencia en hardware AMD Strix Halo: el proyecto 1bit-MONSTER proporciona guias y benchmarks especificos para Ryzen AI MAX+ 395, lo que permite probar modelos multimodales en esa plataforma.
- Base para fine-tuning multimodal ligero: al ser Apache 2.0 y estar en formato GGUF, sirve como punto de partida para tareas especificas de vision-lenguaje en entornos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card documenta metricas de calidad de cuantizacion y rendimiento en CPU:

| Metrica | Valor |
|---|---|
| KLD medio (Q8_0 vs BF16) | 0.001116 ± 0.000034 |
| Coincidencia top-1 | 97.623 ± 0.239 % (SE agrupado 0.210 %) |
| KLD maximo | 0.075063 |
| Prefill CPU (pp512) | 53.8 ± 13.6 tok/s |
| Decode CPU (tg128) | 12.8 ± 0.7 tok/s |
| Coseno embeddings vision (CPU) | 0.99989 |
| Coseno embeddings vision (Vulkan) | 0.99944 |

Instrumento: `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2; `llama-bench` con 3 repeticiones en CPU (4 hilos).

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 5.4 GB en disco; el archivo Q8_0 del modelo de lenguaje y el mmproj F16 requieren aproximadamente 3-6 GB de memoria en funcion del backend y la longitud de contexto.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible. El proyecto menciona soporte para AMD Strix Halo (Radeon 8060S) y CPU.
- GPU de consumo: cabe razonablemente en GPUs de 8 GB o superiores por el tamano del archivo Q8_0, siempre que el backend lo soporte.
- Opciones de despliegue: motor 1bit (`1bit serve`), fork de llama.cpp de 1bit-MONSTER (con `--jinja`), y rutas compatibles con formato GGUF (llama.cpp estandar no confirmado para Zamba2). En 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error "Compute error" en copia de estado no soportada); las imagenes en HRX tambien fallan en la torre de vision (issue engine#3549), aunque el texto no se ve afectado y las imagenes funcionan en CPU (`--device cpu`).
- Latencia y throughput: en CPU Q8_0 se miden 53.8 tok/s en prefill y 12.8 tok/s en decode (4 hilos). No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zamba2-VL-2.7B-GGUF (esta ficha) | 3.83B (pesos completos) | no disponible | Apache 2.0 | GGUF (Q8_0, mmproj F16) |
| Zyphra/Zamba2-VL-2.7B (modelo base) | ~2.7B de nombre, 3.83B en pesos | no disponible | Apache 2.0 | safetensors en Hugging Face |
| Qwen2.5-VL (torre de vision) | no disponible | no disponible | Apache 2.0 (segun Qwen2.5-VL) | varios formatos |
| Otros GGUF multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada. La comparativa con otros modelos GGUF multimodales no esta disponible.

## Limitaciones y advertencias
- La cuantizacion Q8_0 introduce una perdida minima frente a BF16 (KLD medio 0.001116, coincidencia top-1 97.623 %), pero no elimina el riesgo de alucinacion propio de modelos de lenguaje.
- La GPU HRX no puede servir esta arquitectura en 1bit OS v2026.49-rc1 (issue engine#3491); las peticiones pueden devolver error de computo. `llama-bench` sigue funcionando.
- Las peticiones de imagen abortan en la torre de vision en la GPU HRX (issue engine#3549); hay que usar `--device cpu` para imagenes, con la latencia adicional que ello implica.
- El conversor GGUF y la plantilla de chat son de 1bit-MONSTER; el uso con llama.cpp estandar podria requerir configuracion adicional o no estar soportado.
- No se dispone de informacion sobre idiomas soportados; el comportamiento en espanol no esta verificado.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el rendimiento en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de la torre de vision.
- En la auditoria de publicacion (engine#3723) se indica que no se publico la receta completa de cuantizacion ni una escala de cuantizaciones (solo Q8_0), lo que limita la reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-2.7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-2.7B
- Repositorio del motor: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PRs del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/16 y https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue de copia de estado no soportada: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de imagenes en HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Auditoria de publicacion: https://github.com/1bit-MONSTER/engine/issues/3723
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales en Hugging Face: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
