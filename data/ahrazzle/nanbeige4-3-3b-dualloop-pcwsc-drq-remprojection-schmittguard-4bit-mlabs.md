# ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs

## Resumen

SiliNanbeige-4.3-3B-v2 es un checkpoint cuantizado a 4 bits derivado de Nanbeige4.3-3B, un transformer "looped" de 22 capas fisicas que se ejecutan dos veces (num_loops = 2). Lo publica Moissanite Labs / Foundation-0 (usuario ahrazzle) como trabajo de investigacion sobre como los modelos con recurrencia amplifican perturbaciones fuera de la variedad de calibracion, y como alternativa de inferencia con muy poca VRAM (3,4742 GiB).

El modelo parte del checkpoint 4 bits v1 (ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit) sin recuantizar ningun peso: los 154 tensores empaquetados SymInt4Linear (qweight y scales) permanecen identicos bit a bit. Sobre esa base se anaden dos mecanismos de estabilizacion: un proyector de entrada REM (eps = 0,30, k = 64) en los 88 puntos donde cada capa lee su entrada, y un guard runtime sin parametros (SchmittMultiBandLoopGuard) que vigila la frontera entre el primer y el segundo bucle.

Es relevante ahora porque documenta de forma honesta un compromiso no uniforme: mejora la perplejidad en WikiText-2 (31,8153 a 31,1992) y la divergencia KL (0,193105 a 0,190704), pero empeora ligeramente en C4 (48,1813 a 49,1356) y baja de 9/16 a 8/16 en una suite de 16 prompts exactos. No es un modelo nuevo ni un benchmark amplio de razonamiento, sino una pieza de investigacion y un checkpoint de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (22 bloques decoder fisicos reutilizados en 2 pasadas, num_loops = 2) con proyector de entrada REM y guard runtime Schmitt |
| Parametros totales | 2.652.404.736 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (lineales decoder empaquetados SymInt4Linear), embeddings, head y normas en 16-bit; etiquetas 8-bit y post-training-quantization |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada de Nanbeige/Nanbeige4.3-3B) |
| Formato de pesos | safetensors (requiere trust_remote_code=True) |

Datos adicionales del checkpoint: tamano 3,7304 GB (3,4742 GiB), repo de 3,8 GB, 88 proyectores de entrada de rango 64, guard de cero parametros.

## Arquitectura y entrenamiento

La arquitectura base es un transformer looped: los mismos 22 bloques decoder se ejecutan en dos pasadas secuenciales, de modo que las direcciones no fundamentadas que quedan fuera de la Hessiana de calibracion pueden amplificarse entre pasadas en lugar de atenuarse. El checkpoint v1 abordaba el problema de la cuantizacion a 4 bits cuantizando frente a la Hessiana conjunta de Loop-1 y Loop-2 (PC-WSC + DRQ) en lugar de solo Loop-1.

La v2 mantiene intactos los 154 tensores qweight y scales y anade dos defensas ortogonales. REM aplica, en cada uno de los 88 sitios de entrada de los lineales del decoder, una matriz fija factorizada ortogonal a la Hessiana que resta el 30% de la entrada a lo largo de 64 direcciones seleccionadas donde el segundo bucle se desvia de los datos calibrados. El guard Schmitt compara los estados de Loop-1 y Loop-2 y busca cuatro senales de aviso (crecimiento excesivo, cambio insuficiente, angulos repetidos, perdida de alineacion); solo actua tras varios bloques con senal mala y entonces amortigua Loop-2 hacia Loop-1. Se incluyeron controles nulos emparejados con bases de proyeccion aleatorias en el mismo complemento ortogonal, que empeoraron las medidas de deriva.

No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base Nanbeige4.3-3B en la informacion proporcionada. Tampoco se detalla si hubo RLHF o DPO. Si se menciona un kernel Triton para decodificacion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Modelo de investigacion sobre estabilidad de transformers looped y propagacion de perturbaciones fuera de manifold.
- Inferencia de bajo consumo de VRAM (3,4742 GiB de checkpoint).
- Decodificacion acelerada mediante kernel Triton (10,59 tok/s en GPU L4; 1,17 tok/s en PyTorch plano).
- Guard runtime con supresion de oscilacion (93,75% de supresion de chattering-flip) y 0/76 falsos positivos en texto limpio.
- Robustez adversarial medida: DreamAmp -9,53%, AdvPost -5,34%, AdvGain -17,17% frente a v1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion sobre transformers looped: el checkpoint permite reproducir experimentos de deriva entre pasadas comparando v1 y v2 con pesos identicos, aislando el efecto de REM y del guard Schmitt.
- Evaluacion de tecnicas de cuantizacion post-training: sirve como caso de estudio de cuantizacion 4-bit frente a Hessiana conjunta de dos bucles, con metricas de perplejidad y KL publicadas.
- Inferencia en entornos con VRAM limitada: con 3,4742 GiB de checkpoint puede desplegarse en GPUs de gama media o en instancias pequenas donde un modelo de 3B en 16 bits no cabria comodamente.
- Pruebas de robustez adversarial en pipelines de evaluacion: las metricas DreamAmp, AdvPost y AdvGain permiten integrar el modelo en suites que midan sensibilidad a perturbaciones inyectadas.
- Prototipado de mecanismos de guard en runtime: el SchmittMultiBandLoopGuard es un componente sin parametros que puede estudiarse o portarse a otros modelos recurrentes.
- Experimentos de calibracion y proyeccion ortogonal: los 88 proyectores REM de rango 64 y los controles nulos emparejados son material directo para estudiar metodos de proyeccion de entrada.
- Generacion de texto en ingles para demos tecnicas: el pipeline conversational permite conversaciones basicas, aunque el autor advierte que no es un modelo orientado a benchmarks amplios de razonamiento.

## Benchmarks y rendimiento

| Metrica | v2 (este modelo) | v1 (4-bit) | 16-bit base |
|---|---|---|---|
| Perplejidad WikiText-2 | 31,1992 | 31,8153 | 31,7334 |
| Perplejidad C4 | 49,1356 | 48,1813 | no disponible |
| Divergencia KL (WikiText-2) | 0,190704 | 0,193105 | no disponible |
| Suite de 16 prompts (exactos) | 8/16 | 9/16 | 9/16 |
| DreamAmp | -9,53% vs v1 | referencia | no disponible |
| AdvPost | -5,34% vs v1 | referencia | no disponible |
| AdvGain | -17,17% vs v1 | referencia | no disponible |
| Falsos positivos del guard en texto limpio | 0/76 | no aplica | no aplica |
| Supresion de chattering-flip | 93,75% | no aplica | no aplica |
| Decodificacion en L4 (Triton) | 10,59 tok/s | no disponible | no disponible |
| Decodificacion en L4 (PyTorch plano) | 1,17 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,4742 GiB en disco; el autor indica que esta pensado para inferencia de baja VRAM, aunque no detalla el pico de memoria en ejecucion.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA L4 (10,59 tok/s con kernel Triton, 1,17 tok/s en PyTorch plano).
- Cabe en GPU de consumo: no se confirma explicitamente, pero por tamano del checkpoint (3,4742 GiB) es compatible con GPUs de consumo con al menos 4-6 GB de VRAM libres; no hay datos de pruebas en RTX 4090 u otras.
- Opciones de despliegue: transformers con trust_remote_code=True (codigo personalizado, etiqueta custom_code); kernel Triton incluido para decodificacion. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,59 tok/s en L4 con Triton; 1,17 tok/s en PyTorch plano en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliNanbeige-4.3-3B-v2 (este) | 2.652.404.736 | no disponible | PPL WikiText-2 31,1992; C4 49,1356; 8/16 exactos | Apache 2.0 | Hugging Face (93 descargas, 0 likes) |
| ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit (v1) | no disponible | no disponible | PPL WikiText-2 31,8153; C4 48,1813; 9/16 exactos | Apache 2.0 (heredada) | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base 16-bit) | no disponible | no disponible | PPL WikiText-2 31,7334; 9/16 exactos | Apache 2.0 | Hugging Face |
| ahrazzle/SiliNanbeige-4.3-3B-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que no es un modelo nuevo ni un benchmark amplio de razonamiento, sino una pieza de investigacion y un checkpoint de baja VRAM.
- La mejora no es uniforme: C4 empeora de 48,1813 a 49,1356 y la suite de 16 prompts exactos baja de 9/16 a 8/16.
- El guard Schmitt detecta perturbaciones inyectadas groseras, pero no perturbaciones suaves dentro del manifold.
- Solo se declara soporte de ingles; no hay datos de rendimiento multilingue.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- El rendimiento en PyTorch plano es muy bajo (1,17 tok/s en L4); el uso practico depende del kernel Triton.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni de soporte de tool calling o agentes.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada: permite uso comercial, pero al ser un derivado cuantizado conviene verificar las condiciones del modelo base Nanbeige4.3-3B y del checkpoint v1.
- El modelo tiene 93 descargas y 0 likes, y fue creado en diciembre de 2026; el ecosistema y el soporte de la comunidad son minimos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs
- Modelo base 16-bit: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint padre v1 (4-bit): https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Repositorio relacionado: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2
- Coleccion: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7769
- SiliQuant: https://github.com/Moissanite-Labs/siliquant
- bi0: https://github.com/Foundation-0/bi0
- Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2/blob/main/LICENSE
