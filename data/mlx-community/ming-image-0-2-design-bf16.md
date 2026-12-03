# mlx-community/Ming-Image-0.2-Design-bf16

## Resumen

Ming-Image-0.2-Design es un modelo de generación de imágenes texto-a-imagen orientado al diseño gráfico: carteles, imágenes de producto para comercio electrónico, borradores de interfaz, señalética y tipografía. Lo desarrolla inclusionAI, y esta ficha cubre la conversión a formato MLX (bf16) publicada por mlx-community para ejecutarse en Apple Silicon. Su rasgo diferencial es que genera imágenes RGBA nativas, es decir, con canal alfa real, lo que permite obtener composiciones con transparencia directamente del modelo en lugar de recortarlas a posteriori.

La arquitectura es un pipeline híbrido: un MLLM BailingMM2 (Ling-mini-2.0, basado en mezcla de expertos) con un ViT Qwen2.5 condiciona un DiT de estilo S3-DiT mediante tokens de consulta aprendibles y un flujo directo de estados ocultos, y un VAE de Qwen-Image de 4 canales decodifica color y alfa. La versión 0.2 mantiene idénticos el MLLM y el VAE respecto a 0.1, y reentrena el conector, los tokens de consulta, las cabezas de proyección y el DiT.

Es relevante ahora porque la 0.2 corrige varios defectos de la 0.1 en el terreno del alfa nativo y de la fidelidad del condicionamiento, y porque la conversión MLX permite ejecutarlo en Macs con Apple Silicon sin depender de CUDA. El repositorio ocupa 49,8 GB en bf16, con variantes cuantizadas de 8 y 4 bits publicadas por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline difusión: MLLM BailingMM2 (Ling-mini-2.0 MoE + ViT Qwen2.5) como condicionador, conector Qwen2-1.5B no causal, DiT S3-DiT y VAE RGBA de Qwen-Image de 4 canales |
| Parametros totales | no disponible (desglose por componente: MLLM 34,0 GB, conector 3,1 GB, DiT 12,3 GB, VAE 0,25 GB, mlp 0,12 GB en bf16/f32) |
| Parametros activos | no disponible (el MLLM es MoE, pero no se detalla el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo), 8 bits (28,3 GB), 4 bits (20,5 GB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors, estructura estilo diffusers, librería MLX |

## Arquitectura y entrenamiento

El modelo no es un transformer de difusión al uso, sino un sistema compuesto por etapas. Un MLLM BailingMM2 basado en Ling-mini-2.0 (mezcla de expertos) con codificador visual Qwen2.5 procesa el prompt y produce condicionamiento mediante tokens de consulta aprendibles y una corriente directa de estados ocultos. Ese condicionamiento alimenta un DiT S3-DiT de estilo Z-Image que realiza la difusión, y un VAE de 4 canales derivado de Qwen-Image decodifica la salida en RGBA. Un conector Qwen2-1.5B no causal actúa como puente entre el MLLM y el DiT.

Respecto a la 0.1, la 0.2 conserva byte a byte el MLLM y el VAE y reentrena el conector, los tokens de consulta, las cabezas de proyección y el DiT. La conversión MLX se hizo desde la revisión upstream `3538f4c3`, verificando cada fichero de pesos contra su sha256; el único cambio de precisión es la conversión f32 a bf16 del conector, idéntica a la que aplica el port al cargar el checkpoint original, de modo que los parámetros resultan bit a bit equivalentes (338 tensores comprobados en CPU y GPU). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen con salida RGBA nativa, incluido canal alfa real.
- Diseño gráfico aplicado: carteles, imágenes principales de comercio electrónico, borradores de interfaz, señalética y tipografía.
- Renderizado de texto en la imagen: en las pruebas de señalética acierta cadenas exactas en 119 de 122 casos y todas las cadenas en 13 de 16 paneles.
- Reserva de zonas libres de texto para superponer contenido después, con 20 de 20 zonas limpias y sin texto.
- Transparencia dirigida por prompt: admite peticiones de lienzo transparente y distingue entre fondo transparente y fondo blanco.
- Condicionamiento multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido, por tratarse de un modelo de imagen.

## Casos de uso

- Carteles y señalética: el modelo está entrenado para colocar cadenas de texto legibles en paneles a 1024² y 2048², lo que permite generar carteles con titulares y rótulos ya compuestos sin retoque tipográfico posterior.
- Imágenes de producto para comercio electrónico: la salida RGBA permite montar el producto sobre fondos de tienda distintos sin recortes manuales, usando la petición de lienzo transparente que el modelo reconoce.
- Borradores de interfaz y UI: genera composiciones con zonas reservadas limpias y sin texto, pensadas para que el equipo de diseño superponga después etiquetas y controles reales.
- Composición publicitaria multicapa: al producir alfa nativo, la imagen puede apilarse sobre otras capas en herramientas de diseño sin artefactos de borde ni halos blancos.
- Prototipado rápido de piezas gráficas en Mac: la conversión MLX y las variantes de 8 y 4 bits permiten iterar en un Mac con Apple Silicon sin GPU dedicada, con un pico de memoria de 49,9 GB en el caso bf16.
- Generación de material para impresión y gran formato: soporta resoluciones de 2048² y 2560×1440 con decodificación VAE por bloques y ruta de subida por teselas, acotando el consumo de memoria.
- Automatización de variantes de marca: con prompts estructurados que declaren la capa de fondo, el modelo no filtra transparencia no deseada (0 de 16 paneles de texto en las pruebas), lo que facilita lotes reproducibles.

## Benchmarks y rendimiento

Los datos disponibles son puertas de calidad internas del port, comparando 0.2 con 0.1 sobre los mismos prompts, el mismo ruido semillado y los mismos evaluadores, en bf16 sobre GPU:

| Prueba | 0.1 | 0.2 |
|---|---|---|
| Paneles de texto (8 paneles a 1024² y 2048²): cadenas exactas | 117/122 | 119/122 |
| Paneles de texto: todas las cadenas exactas | 12/16 | 13/16 |
| Zonas reservadas para texto: limpias · sin texto | 19/20 · 20/20 | 20/20 · 20/20 |
| De esas zonas, hueco transparente en lugar de respaldo | 1 | 4 |
| Prompts escuetos dibujados sobre lienzo transparente sin pedirlo | 1/6 | 4/6 |
| Alfa nativo, frase 1 (6 sujetos) | 4/6 | 6/6 |
| Alfa nativo, frase 2 | 5/6, uno con tablero de ajedrez en el alfa | 6/6, ninguno |
| Deriva del condicionamiento, bf16 frente a verdad fp32 (relL2 del flujo aprendible) | 0,12–0,14 | 0,003 |

Paridad numérica del port Swift frente a la referencia PyTorch sobre estos pesos, en fp32 sobre CPU: S3-DiT a 256² y 1024² con relL2 ≤ 2,1e-5; estados ocultos del MoE ≤ 2,8e-6; salidas de condicionamiento ≤ 1,9e-6; VAE, planificador, tokenizador, plantilla de chat e ids de posición 3D exactos o ≤ 3,5e-6. En generación extremo a extremo de 2 pasos en fp32, los latentes finales dan relL2 2,6e-6 y la salida RGBA queda dentro de 1 LSB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no aplicar a un modelo de imagen.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 49,8 GB para los pesos en bf16; variante de 8 bits de 28,3 GB para Macs de 48 GB; variante de 4 bits de 20,5 GB para Macs de 36 GB.
- Memoria residente tras la carga (medida en M5 Max): 13,2 GB, correspondientes al DiT y al VAE.
- Pico de memoria: 49,9 GB tanto a 1024² como a 2048² y 2560×1440. El pico lo marca la etapa de condicionamiento, que carga el MLLM de 34 GB, condiciona el prompt y lo libera antes del denoising.
- GPU recomendadas: no disponible para CUDA; el formato es MLX y está pensado para Apple Silicon. No se documentan requisitos para A100, H100 ni RTX 4090 en esta conversión.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: un Mac con 36 GB de memoria unificada ejecuta la variante de 4 bits y uno con 48 GB la de 8 bits. En bf16 se necesita un Mac con al menos 64 GB para cubrir el pico de 49,9 GB con margen.
- Opciones de despliegue: MLX con el port Swift `ming-image-swift` (v0.4.0 o posterior; se recomienda 0.4.1 o posterior, que aplana sobre blanco cualquier petición que no sea `background: .transparent`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto o resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design (esta ficha, MLX bf16) | Texto-a-imagen con condicionador MLLM MoE | RGBA | 1024², 2048², 2560×1440 en las pruebas | MIT | Hugging Face, variantes 8 y 4 bits |
| Ming-Image-0.1-Design | Misma arquitectura, pesos anteriores | RGBA | Igual | MIT | Hugging Face, bf16 y variantes MLX |
| Ming-Image-0.1-Design-Layer | Descomposición por capas de la 0.1 | RGBA por capas | Igual | MIT | Hugging Face; no hay versión 0.2 |

Frente a la 0.1, la 0.2 mejora la exactitud del texto (119/122 frente a 117/122), el alfa nativo (6/6 frente a 4/6 en la primera frase) y reduce drásticamente la deriva del condicionamiento (0,003 frente a 0,12–0,14). En cambio, la 0.1 sigue siendo mejor para respaldos de zonas reservadas, porque la 0.2 deja huecos transparentes donde debería haber un fondo en 4 de 20 casos. La comparación con modelos de difusión de propósito general (Stable Diffusion, FLUX u otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Fuga de transparencia en peticiones opacas: el modelo dibuja RGBA siempre, y en la 0.2 deja parte del lienzo transparente cuando el prompt no declara fondo o pide un área "abierta". Ocurrió en 4 de 6 prompts escuetos y en 4 de 20 diseños con zona reservada. Ninguna frase de prompt probada lo evita; solo un prompt que declare el fondo o un prompt estructurado con capa de fondo queda limpio (0 de 16 paneles de texto).
- Texto operativo exacto: aunque mejora, tres paneles siguen fallando y cada uno lleva una palabra mal escrita, por lo que el texto crítico requiere verificación manual.
- Idiomas: solo inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al ser un modelo entrenado con datos web y orientado a diseño, es previsible que herede sesgos de representación y de estilo de esos datos.
- Alucinación visual: no se cuantifica; el modelo puede inventar elementos tipográficos o de marca en la imagen, especialmente con prompts escuetos.
- Licencia MIT, que permite uso comercial, pero conviene revisar el fichero LICENSE del modelo base en inclusionAI/Ming-Image-0.2-Design por si hubiera condiciones adicionales.
- Restricciones de plataforma: esta conversión depende de MLX y de un port Swift; no hay ruta documentada para CUDA, vLLM ni llama.cpp, lo que limita el despliegue en servidores con GPU NVIDIA.
- Consumo de memoria elevado: el pico de 49,9 GB en bf16 lo hace inviable en Macs de 32 GB o menos, y obliga a las variantes cuantizadas.
- Escenas que llenan el encuadre siguen devolviendo alfa opaco, por lo que la transparencia no es universal.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Licencia del modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/blob/main/LICENSE
- Variante de 8 bits: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-8bit
- Variante de 4 bits: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-4bit
- Versión anterior en bf16: https://huggingface.co/mlx-community/Ming-Image-0.1-Design-bf16
- Descomposición por capas de la 0.1: https://huggingface.co/mlx-community/Ming-Image-0.1-Design-Layer-bf16
- Port Swift/MLX: https://github.com/xocialize/ming-image-swift
