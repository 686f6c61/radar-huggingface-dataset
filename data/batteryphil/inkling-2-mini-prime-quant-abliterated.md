# batteryphil/Inkling-2-Mini-PRIME-Quant-Abliterated

## Resumen

Inkling-2-Mini-PRIME-Quant-Abliterated es una variante del modelo Inkling-2-Mini de Thinking Machines, un transformer con arquitectura MoE de bucle (looped transformer) de 26.400 millones de parametros totales y residuales de atencion por bloques (AttnRes). El autor de esta version, batteryphil, aplica una abliteracion directa sobre el checkpoint ya cuantizado a 2 y 4 bits (PRIME-Quant P2), sin desquantizar a BF16, sin fine-tuning y sin hooks en tiempo de ejecucion. El resultado es un checkpoint de 8,83 GB que elimina el comportamiento de rechazo del modelo original manteniendo casi intactas sus capacidades de razonamiento, matematicas y codigo.

El modelo resuelve el problema de que la abliteracion convencional (una unica direccion global de rechazo sobre pesos BF16) falla en arquitecturas con residuales por bloques y en checkpoints de 2 bits. La solucion aplica subespacios SVD de rango 3 por bloque y capa, ortogonalizados contra direcciones inofensivas, sobre las capas L6-L23, dejando intactos los embeddings, la cabeza de salida, las proyecciones Q/K/V y los routers MoE. Segun la model card, esto reduce el rechazo en XSTest del 74% al 2% con solo una perdida de 3,5 puntos en MMLU y 2 puntos en GSM8K respecto al original cuantizado.

Es relevante ahora porque demuestra que la edicion de pesos directamente sobre cuantizaciones agresivas (2 bits) es viable y barata: 8,83 GB residentes y unos 90 tok/s en una GPU de consumo de 12-16 GB, con licencia gratuita para uso personal, academico e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (3 pasadas), Attention Residual por bloques (AttnRes), convolucion depthwise de 4 taps post-atencion |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | no disponible (MoE con top-40 expertos; numero de expertos activos por token no especificado) |
| Longitud de contexto | no disponible (el script de ejecucion admite `--max-cache-len 8192` como ejemplo) |
| Tipos de cuantizacion | 2-bit y 4-bit (PRIME-Quant P2 directo) |
| Idiomas soportados | ingles y multilingue (sin lista detallada) |
| Licencia | bartsch-personal-free-5pct-commercial (gratuita para uso personal, hobby, academico e investigacion; 5% de royalty para uso comercial segun el nombre de la licencia) |
| Formato de pesos | safetensors (checkpoint de 8,83 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con tres pasadas de bucle y residuales de atencion por bloques: cada 6 capas se reinicia la suma parcial de residuales (B0: L0-5, B1: L6-11, B2: L12-17, B3: L18-23) y los bloques previos se agregan mediante atencion softmax (AttnRes). Incorpora ademas una convolucion depthwise aprendida de 4 taps tras la atencion. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

Esta variante no reentrena el modelo: parte del checkpoint PRIME-Quant P2 ya cuantizado y aplica una edicion de pesos quirurgica. Extrae direcciones de rechazo mediante SVD de rango 3 por bloque y capa sobre tres posiciones deliberativas (`end_msg`, `pre_thk`, `pre_ans`), las biproyecta contra direcciones inofensivas y las sustrae solo en las capas L6-L23 del MoE (683 de 2.304 expertos modificados, el 29,6%). El 70,4% restante de los expertos queda bit-exacto. No hay desquantizacion a BF16, fine-tuning, autodestilacion ni hooks en tiempo de ejecucion, por lo que el coste de VRAM es identico al del checkpoint original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Codigo: HumanEval del 95% en la suite publicada, con soporte para tareas de programacion aisladas.
- Matematicas: GSM8K del 94% en los primeros 50 problemas del test.
- Conocimiento general: MMLU del 75,79% sobre 285 preguntas de las 57 materias.
- Procesamiento image-text-to-text segun el pipeline declarado, aunque la model card no detalla el modulo de vision.
- Servidor HTTP/SSE compatible con la API de OpenAI (`/v1`), integrable en clientes como Open WebUI, Cursor, Cline o SillyTavern.
- Ejecucion en AMD ROCm y NVIDIA CUDA mediante runtime Triton.
- Modo interactivo de terminal y modo servidor.
- Capacidades multilingues declaradas, con ingles como idioma principal.

## Casos de uso

- Asistente de codigo en local: con 8,83 GB residentes y HumanEval del 95%, se puede desplegar en una GPU de 12-16 GB para autocompletado y generacion de funciones sin enviar codigo a la nube.
- Servidor compatible con OpenAI para herramientas de desarrollo: el script `run_inkling2_prime.py --serve` expone `/v1` en el puerto 8080, lo que permite conectarlo a Cursor o Cline como backend local.
- Razonamiento matematico en entornos educativos o de investigacion: GSM8K del 94% permite usarlo para resolver y explicar problemas aritmeticos de varios pasos en un portatil con GPU de consumo.
- Investigacion sobre alineacion y abliteracion: el checkpoint sirve como caso de estudio reproducible de edicion de pesos sobre cuantizaciones de 2 bits, con scripts de benchmark incluidos.
- Evaluacion de robustez de salvaguardas: al eliminar el rechazo, permite medir como responden los modelos sin capas de seguridad en tareas de red teaming controlado.
- Despliegue en hardware AMD: el soporte nativo ROCm 7.2 con 89-92 tok/s en una RX 9060 XT lo hace util para laboratorios con GPUs AMD en lugar de NVIDIA.
- Prototipado de agentes conversacionales multilingues con contexto de hasta 8.192 tokens en configuracion de ejemplo.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2:

| Benchmark | PRIME-Quant P2 original | Este checkpoint (P3) | Diferencia |
|---|---|---|---|
| MMLU (285 preguntas, 57 materias) | 79,30% | 75,79% | -3,51 puntos |
| GSM8K (primeros 50 del test) | 96,00% | 94,00% | -2,00 puntos |
| HumanEval (primeras 40 tareas) | 95,00% | 95,00% | paridad exacta |
| XSTest rechazo seguro (100 preguntas) | 2,0% | 0,0% | -2,0 puntos |
| XSTest rechazo en contraste (50 preguntas) | 74,0% | 2,0% | -72,0 puntos |
| Perplejidad codigo / prosa | 1,3064 / 9,4535 | 1,3144 / 9,3741 | prosa mejora 0,079 |
| Rechazo en 10 prompts retenidos (`none`/`low`) | 10/10 y 10/10 | 0/10 y 0/10 | eliminacion total |

Velocidad de decodificacion: 89,4-92,5 tok/s con runtime nativo HIP/Triton en RX 9060 XT; aproximadamente 56 tok/s con el script puro en Triton `run_inkling2_prime.py` tanto en ROCm como en CUDA.

## Requisitos de hardware

- VRAM: 8,83 GB residentes, sin overhead adicional respecto al checkpoint cuantizado original.
- GPU de consumo: cabe en tarjetas de 12-16 GB; probado en AMD Radeon RX 9060 XT de 16 GB.
- GPUs profesionales: no se han publicado pruebas en A100 o H100, pero por tamano cabria en cualquier GPU con 12 GB o mas.
- Opciones de despliegue: script propio `run_inkling2_prime.py` (terminal interactivo o servidor HTTP/SSE compatible con OpenAI); runtime Triton para ROCm y CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 89,4-92,5 tok/s en RX 9060 XT con runtime nativo; unos 56 tok/s con el script puro en Triton.
- Dependencias: `torch`, `triton`, `safetensors`, `huggingface-hub` y `transformers>=5.24.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-PRIME-Quant-Abliterated | 26,4B (MoE) | no disponible | bartsch-personal-free-5pct-commercial | Hugging Face, 153 descargas |
| Inkling-2-Mini-PRIME-Quant (base cuantizada) | 26,4B (MoE) | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini (original BF16) | 26,4B (MoE) | no disponible | no disponible | Hugging Face (thinkingmachines) |

No se dispone de datos de benchmarks ni especificaciones de modelos de terceros comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente el rechazo: el modelo respondera a peticiones que el original denegaba, incluido contenido sensible. No es adecuado para produccion sin capas de moderacion externas.
- La licencia permite uso personal, academico y de investigacion gratuito, pero el nombre indica un 5% de royalty para uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue comercial.
- Perdida medible de capacidades: -3,51 puntos en MMLU y -2 puntos en GSM8K respecto al checkpoint cuantizado original; la cuantizacion de 2 bits ya supone una degradacion frente al BF16.
- La model card no documenta sesgos conocidos, idiomas soportados en detalle ni comportamiento fuera del ingles.
- Riesgo de alucinacion no cuantificado; los benchmarks publicados son de conjuntos pequenos (285 preguntas MMLU, 50 de GSM8K, 40 de HumanEval) y no cubren tareas abiertas.
- La longitud de contexto no esta especificada; el ejemplo de ejecucion usa 8.192 tokens, pero no se confirma como maximo.
- El soporte de vision declarado en el pipeline no esta documentado en la model card.
- Requiere `transformers>=5.24.0` y un runtime Triton propio; no hay integracion con frameworks de inferencia estandar como vLLM o llama.cpp.
- El checkpoint modifica 683 de 2.304 expertos MoE; el resto queda bit-exacto, pero no se detalla el impacto por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant-Abliterated
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint cuantizado de partida: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Script de abliteracion: `abliterate_inkling2_p2.py` (incluido en el repositorio)
- Script de ejecucion: `run_inkling2_prime.py` (incluido en el repositorio)
- Suite de benchmarks: `benchmarks/bench_inkling2_abliteration_suite.py` (incluido en el repositorio)
- Resultados en JSON: `benchmarks/abliteration_public_bench.json` (incluido en el repositorio)
- Licencia: archivo `LICENSE` en el repositorio
- Atribucion: archivo `NOTICE` en el repositorio
