# abbuibuibui/Yunyun-Lora

## Resumen

Yunyun-Lora es un LoRA de personaje no oficial para Yunyun, el personaje de *KonoSuba: God's Blessing on This Wonderful World!*, desarrollado por el usuario abbuibuibui. El repositorio contiene en realidad dos linajes de modelos distintos: en la raíz se encuentran los pesos para la familia SDXL (entrenados sobre waiIllustriousSDXL v17) y en el subdirectorio `moss/` una variante entrenada sobre MOSS-Image Base. Ambos linajes no son intercambiables y requieren modelos base y recetas de prompt diferentes.

El modelo resuelve un problema acotado: la generación fiable y consistente de un personaje concreto en pipelines de difusión texto-a-imagen, incluyendo variantes de vestuario (traje de aventurera, uniforme de la Escuela Demoníaca Carmesí, ropa de gimnasio y ropa de estar por casa). Para el linaje SDXL se publican siete épocas formales (E1–E7), con E6 (`yunyun_rE6S1008-000006.safetensors`) como opción recomendada a fuerza 0.8. Para el linaje MOSS se publican diez épocas (E1–E10), con E9 (`moss/yunyun-000009.safetensors`) recomendada a fuerza 1.0.

Es relevante ahora por dos motivos: la consolidación de la familia Illustrious como base estándar de anime en SDXL, y la aparición de MOSS-Image como una tercera línea de modelos de difusión con receta propia. El repositorio documenta ambos linajes por separado, con hashes SHA-256, evaluación horizontal pública y notas de entrenamiento, lo que facilita la reproducibilidad. El tamaño del repositorio es de 3.1 GB y acumula 122 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión latente (SDXL/Illustrious en raíz; MOSS-Image en `moss/`) |
| Parametros totales | no disponible (LoRA de rango 32, alpha 16, sobre UNet y text encoders) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen texto-a-imagen) |
| Tipos de cuantizacion | no disponible; pesos en bf16 durante el entrenamiento |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m (pesos); personaje con derechos de sus titulares; uso fan no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de personaje para SDXL, entrenado sobre waiIllustriousSDXL v17. La configuración declarada es dim 32 / alpha 16, aplicada tanto a la UNet como a los text encoders, con optimizador AdamW8bit, learning rate de 1e-4 en la UNet y 5e-5 en el text encoder, precisión bf16 y buckets de 1024. El dataset consta de 60 imágenes fijas repartidas en cuatro carpetas de vestuario; las captions comienzan con `yunyun_konosuba, <outfit>, …`, con `keep_tokens=2` y repeats=3. Se entrenaron siete épocas, con E6 y E7 derivadas de la reanudación `yunyun_rE6S1008`.

El segundo linaje, bajo `moss/`, se entrenó sobre MOSS-Image Base y sus imágenes de muestra se renderizaron sobre MOSS Cat Tower v2. No es SDXL: no debe cargarse sobre WAI Illustrious ni reutilizar la receta de prompt del linaje principal. Se publican diez épocas (`yunyun-000001` a `yunyun-000009`, más `moss/yunyun.safetensors` como E10, no recomendada). La receta de inferencia documentada para E9 es Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26 y lienzo de 1088×1456.

## Capacidades

- Generación de imágenes de un personaje concreto (Yunyun) con identidad consistente: pelo castaño largo, ojos marrones, mechones laterales y cinta roja en el pelo.
- Control de vestuario mediante tokens específicos: `yunyun_konosuba_adventurer_outfit` (28/60 imágenes), `yunyun_konosuba_crimson_demon_school_outfit` (24/60), gimnasio (5/60) y ropa de estar por casa (3/60).
- Composición de escenas variadas: retrato frontal, tres cuartos, perfil, cuerpo completo, fondo simple y fondo complejo, según la evaluación publicada.
- Compatibilidad con prompts de estilo anime en la familia Illustrious (etiquetas tipo `masterpiece`, `best quality`, `absurdres`, `anime screencap`).
- En el linaje MOSS, generación guiada por una frase descriptiva precedida del token `yunyun_konosuba.`, sin etiquetas de calidad al estilo WAI.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo: es exclusivamente un adaptador de difusión texto-a-imagen.

## Casos de uso

- Ilustración de fan art de personaje: cargar el LoRA E6 a fuerza 0.8 sobre waiIllustriousSDXL v17 y generar retratos o cuerpo completo con el token de identidad y el de vestuario de aventurera, que es el token más fuerte según la model card.
- Series de ilustraciones consistentes para un proyecto narrativo: mantener el mismo LoRA, fuerza y semilla base para producir un conjunto de imágenes del personaje en distintas poses y escenarios, aprovechando la evaluación de escenas (retrato, tres cuartos, perfil, sentada) ya documentada.
- Variantes de vestuario en un mismo lote: alternar entre el token de traje de aventurera y el de uniforme de la Escuela Demoníaca Carmesí para cubrir dos arcos visuales del personaje; el segundo requiere obligatoriamente su token alternativo.
- Pruebas comparativas de épocas: usar la matriz de evaluación publicada (E5/E6/E7 a pesos 0.4, 0.6, 0.8 y 1.0 sobre 10 escenas) como punto de partida para seleccionar la época según el estilo deseado, en lugar de reentrenar.
- Integración en un pipeline de generación por lotes con `diffusers`: al ser pesos safetensors compatibles con la librería, se pueden cargar como adaptadores LoRA y encadenar con el modelo base en scripts automatizados de renderizado.
- Exploración del linaje MOSS: para usuarios que ya trabajan con MOSS-Image Base o MOSS Cat Tower v2, cargar `moss/yunyun-000009.safetensors` a fuerza 1.0 y usar la receta Euler/50 pasos/CFG 3/shift 5 para obtener el resultado recomendado por el autor.
- Documentación y catalogación de adaptadores: el repositorio incluye hashes SHA-256 por época y notas de entrenamiento, lo que permite verificar integridad de pesos en un registro interno de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud de personaje) en la información disponible. La evaluación publicada es cualitativa y visual: siete épocas formales cribadas a fuerza 0.8 sobre rostro, traje de aventurera y token de escuela; E5–E7 entraron en una matriz de pesos con 10 escenas a 0.4/0.6/0.8/1.0. El autor concluye que E6 ofrece el mejor equilibrio general a 0.8 y que E7 queda cerca. Para el linaje MOSS, la recomendación de E9 a 1.0 se basa en muestras renderizadas sin retoque sobre Cat Tower v2 bf16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de la familia, un LoRA SDXL se suma al modelo base; el repositorio ocupa 3.1 GB en total y el archivo E9 del linaje MOSS pesa 148.785.304 bytes.
- GPU recomendadas: no disponible en la información proporcionada.
- Ajuste en GPU de consumo: no confirmado en la documentación; depende del modelo base SDXL/Illustrious o MOSS-Image que se cargue, no del LoRA en sí.
- Opciones de despliegue: la librería declarada es `diffusers`, por lo que la carga como adaptador LoRA es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. La receta de inferencia documentada para el linaje MOSS es de 50 pasos con CFG 3 y SLG skip, y para el linaje SDXL de 28 pasos con CFG 4.5 y CLIP skip 2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, el adaptador se posiciona frente a otros LoRA de personaje de la familia Illustrious por su documentación de épocas y evaluación pública, pero no se aportan cifras que permitan una comparación objetiva.

| Modelo | Base | Épocas publicadas | Fuerza recomendada | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Yunyun-Lora (este) | waiIllustriousSDXL v17 / MOSS-Image Base | 7 (SDXL) + 10 (MOSS) | 0.8 (SDXL) / 1.0 (MOSS) | creativeml-openrail-m | Evaluación visual, sin métricas |
| LoRA de personaje Illustrious genérico | Illustrious | no disponible | no disponible | variable | no disponible |
| LoRA de personaje SDXL genérico | SDXL | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Dos linajes incompatibles en el mismo repositorio: los archivos de la raíz son SDXL/Illustrious y los de `moss/` son MOSS-Image. Cargar unos sobre el modelo base del otro, o mezclar recetas de prompt, produce resultados incorrectos.
- El token de uniforme de la Escuela Demoníaca Carmesí exige su token alternativo; el de gimnasio y el de ropa de estar por casa se entrenaron con muy pocas imágenes (5 y 3 de 60), por lo que su fiabilidad es menor.
- El traje de aventurera es el token más fuerte; el resto de vestuarios puede requerir ajuste de fuerza o de prompt.
- Riesgo de sobreajuste al estilo de la base: el LoRA está pensado para waiIllustriousSDXL / familia Illustrious y puede degradarse sobre otras bases SDXL.
- En el linaje MOSS no deben usarse etiquetas tipo `score_9`, `masterpiece` ni la cadena de tags de WAI, ni apilar un LoRA de estilo.
- Sesgos: no documentados por el autor; al ser un personaje de anime, puede heredar sesgos de representación del dataset base y del dataset de 60 imágenes.
- Alucinación visual: no aplica el concepto de alucinación textual, pero sí existe riesgo de deriva de identidad del personaje fuera de la fuerza recomendada.
- Licencia: CreativeML OpenRAIL-M para los pesos, con uso fan no comercial. Los derechos del personaje pertenecen a sus titulares; es una obra derivada no oficial.
- Idioma: la model card está en inglés y chino; los prompts funcionan mejor en esos idiomas según los tags declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Yunyun-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Yunyun-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Yunyun-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Yunyun-Dataset
- Notas de evaluación horizontal: `evaluation/横向测评记录.md` (incluido en el repositorio)
- README en chino: `README_zh.md` (incluido en el repositorio)
