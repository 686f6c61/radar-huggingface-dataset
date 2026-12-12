# bubskee/qwen3.5-4b-s-lenses

## Resumen

`bubskee/qwen3.5-4b-s-lenses` es un artefacto de interpretabilidad mecánica construido sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo generativo entrenado para producir texto, sino un conjunto de mapas S (S-lens) que permiten leer, para cada una de las 32 capas del decodificador, qué tokens de entrada dejan huella a lo largo de una dirección interna del modelo. Lo publica el usuario independiente bubskee bajo licencia Apache 2.0 y lo etiqueta explícitamente como experimental.

El objetivo es responder a la pregunta de qué entradas activan una neurona o dirección concreta, en contraste con los R/J++ del mismo autor, que miran hacia el vocabulario de salida. El repositorio contiene mapas de ancho completo FP32 (unos 1,68 GB), un lector autónomo en Python, un cuaderno de Colab, diagnósticos de partición por mitades para cada polo de lectura y la procedencia del ajuste. El ajuste se hizo con solo 64 documentos del dataset dclm_100BT-shuffled y, según el propio autor, no ha superado sus umbrales de convergencia declarados.

La relevancia es doble: por un lado ofrece una infraestructura de lectura reproducible sobre un modelo de 4B con anchura residual de 2560 y 9216 neuronas MLP por bloque; por otro, es un ejemplo honesto de publicación con incertidumbre visible, ya que el autor advierte que no debe interpretarse como un catálogo de significados neuronales validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B); artefacto de interpretabilidad sobre sus 32 capas |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no establecida la compatibilidad con modelos cuantizados; el lector usa BF16/FP16 y mapas S en FP32 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mapas S en FP32, lector Python, manifiesto SHA256SUMS) |

## Arquitectura y entrenamiento

El artefacto se apoya en el decodificador de Qwen3.5-4B en la revisión fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. Trabaja sobre bloques 0 a 31 (indexación desde cero), con anchura residual de 2560 y 9216 neuronas MLP por bloque. Define dos puntos de lectura: `mid`, el residual tras la suma del token-mixer y antes de la RMSNorm post-atención y del MLP, que es el sitio de lectura de entrada de la neurona; y `out`, el residual posterior. Cada polo de lectura `+1` es la suma normalizada de las filas normalizadas de gate/up tras la ganancia de la norma post-atención, y `-1` es su diferencia normalizada; el autor subraya que estos ejes no son los signos de la activación con puerta real.

El ajuste se realizó con 64 documentos de `HuggingFaceFW/dclm_100BT-shuffled`. El autor declara explícitamente que este ajuste de 64 documentos no ha pasado sus puertas de convergencia y que se publica para exploración y reproducción con la incertidumbre visible. Cada polo de lectura incluye un coseno de dirección de partición por mitades como diagnóstico de estabilidad. La puntuación de lectura es un alineamiento geométrico `c @ S @ (E[token] - mean(E))`, no una probabilidad ni un efecto causal medido; el centrado desplaza todas las puntuaciones por una constante y no altera el orden. El ranking por defecto excluye tokens especiales, vacíos y UTF-8 inválidos, y no aplica filtros de frecuencia ni alfanuméricos.

## Capacidades

- Lectura de dirección de entrada por neurona: `read_neuron(layer, neuron, pole, top_k)` devuelve los tokens con mayor huella y el coseno de partición por mitades.
- Lectura de covectores arbitrarios: `read(c, layer, target, top_k)` puntúa un covector de anchura 2560 en el sistema de coordenadas residual seleccionado.
- Cálculo de dirección de entrada: `input_direction(c, layer, target)` proyecta un covector al espacio de entrada.
- Huella de token: `token_footprint(token_id, layer, target)` lleva un embedding de token centrado al flujo residual y devuelve su huella.
- Diagnóstico de estabilidad por neurona mediante censo de estabilidad empaquetado (2,36 MB).
- Reutilización de decodificador y tokenizador ya cargados mediante `model=`, `tokenizer=` y `device=` para evitar una segunda carga del modelo base.
- Verificación de integridad del lector mediante el manifiesto `SHA256SUMS`.
- Exploración en CPU o GPU mediante cuaderno de Colab con caché de dos matrices.
- No incluye: z-scores contrastivos por capa, pruebas de legibilidad/FDR ni barridos exactos de token-driver del catálogo upstream.

## Casos de uso

- Investigación de interpretabilidad mecanicista: leer qué tokens de entrada alinean con una neurona concreta en una capa concreta y contrastar el resultado con el coseno de partición por mitades para descartar direcciones inestables.
- Auditoría de polos neuronales: usar el censo de estabilidad empaquetado para filtrar neuronas con dirección poco fiable antes de incluirlas en un estudio, evitando conclusiones sobre polos no cualificados.
- Reproducción de experimentos: el manifiesto SHA256SUMS y la revisión fijada del modelo base permiten replicar exactamente las lecturas en otro entorno, condición necesaria para publicar resultados comparables.
- Docencia y divulgación: el cuaderno de Colab con descarga selectiva (1,68 GB de mapas FP32 más el modelo base aparte) permite demostrar en una sesión práctica cómo se lee una dirección interna sin necesidad de infraestructura propia.
- Desarrollo de herramientas de lectura: el lector `read_slens.py` es un módulo importable que se puede integrar en pipelines propios de análisis de activaciones, reutilizando el decodificador ya cargado.
- Estudio de la relación entrada-salida: combinar estos mapas S con los R/J++ y O-lenses del mismo autor sobre la misma revisión del modelo base para comparar qué tokens de entrada y qué tokens de salida se asocian a una misma dirección.
- Verificación de huellas de embedding: calcular `token_footprint` para un token y capa dados y comprobar si su proyección residual coincide con la dirección de lectura esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de empaquetado numérico y un informe de humo que verifica lecturas estáticas en FP16 y compatibilidad con PyTorch 2.8; advierte que no se probó hardware T4 real y que la compatibilidad con modelos cuantizados no está establecida.

## Requisitos de hardware

- VRAM para los mapas S: aproximadamente 1,68 GB en FP32 para la matriz actual; los medios por mitades opcionales suman unos 3,36 GB adicionales que no se descargan por defecto.
- Modelo base: Qwen3.5-4B en precisión de 16 bits; el lector mantiene el modelo a 16 bits y usa BF16 en GPUs CUDA compatibles, FP16 en GPUs CUDA sin soporte BF16 y BF16 en CPU/MPS.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16; el autor menciona T4 como objetivo del cuaderno de Colab, aunque no probó hardware T4 real. No se especifican requisitos para A100 o H100.
- GPU de consumo: el conjunto cabe en GPUs de consumo con al menos unos pocos GB libres, dado el tamaño del modelo base a 16 bits más 1,68 GB de mapas; no se dan cifras exactas de VRAM total.
- Despliegue: lector propio `read_slens.py`, cuaderno de Colab y carga directa con PyTorch y `transformers==5.14.1`, `huggingface-hub>=1.33,<2` y `safetensors>=0.8,<1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; el lector mantiene una caché de dos matrices y carga solo la matriz actual en el dispositivo.

## Comparativa con modelos similares

| Artefacto | Base | Pregunta que responde | Capas | Licencia | Estado |
|---|---|---|---|---|---|
| bubskee/qwen3.5-4b-s-lenses | Qwen3.5-4B | Qué tokens de entrada dejan huella en una dirección | 0-31 | apache-2.0 | Experimental, ajuste de 64 documentos sin converger |
| bubskee/qwen3.5-4b-r-jpp-lenses | Qwen3.5-4B | Qué mira hacia el vocabulario de salida | no disponible | no disponible | Release relacionado del mismo autor |
| bubskee/qwen3.5-4b-o-lenses | Qwen3.5-4B | Lectores activación-a-texto en L26 y L30 | 26 y 30 | no disponible | Release relacionado del mismo autor |
| Catálogo de neuronas qwen3.5-4b-neuron-catalog | Qwen3.5-4B | Predicciones precalculadas de un ajuste posterior de 1024 documentos | no disponible | no disponible | 589.824 polos, 41.963 provisionalmente soportados bajo BH conjunto y cero bajo BY conjunto |

## Limitaciones y advertencias

- El ajuste de 64 documentos no ha superado las puertas de convergencia declaradas por el autor; no es un catálogo de neuronas convergido ni un conjunto de significados neuronales validados.
- Las puntuaciones de lectura son alineamientos geométricos, no probabilidades ni efectos causales medidos; no deben interpretarse como evidencia de que un token cause una activación.
- Los polos `+1` y `-1` no son los signos de la activación con puerta real; el autor lo advierte explícitamente y no asigna apodos semánticos a las neuronas de ejemplo.
- El ranking por defecto excluye tokens especiales, vacíos e inválidos, pero no aplica filtros de frecuencia ni alfanuméricos; los tokens de espacio en blanco permanecen permitidos.
- No se incluyen z-scores contrastivos por capa, pruebas de legibilidad/FDR ni barridos exactos de token-driver del catálogo upstream.
- La compatibilidad con modelos cuantizados no está establecida; el lector asume pesos y tokenizador exactos de la revisión fijada.
- No se probó hardware T4 real; la compatibilidad con PyTorch 2.8 y lecturas estáticas en FP16 solo se verificó en el informe de humo empaquetado.
- El llamador es responsable de usar los pesos y el tokenizador exactos de la revisión fijada; el lector no lo garantiza.
- No hay datos de sesgos, alucinación ni comportamiento multilingüe del artefacto, ya que no genera texto; esos riesgos corresponden al modelo base Qwen3.5-4B.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero conviene verificar las condiciones del modelo base y del dataset dclm_100BT-shuffled por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bubskee/qwen3.5-4b-s-lenses
- Cuaderno de Colab: https://huggingface.co/bubskee/qwen3.5-4b-s-lenses/resolve/v0.1-64docs-exploratory/colab.ipynb?download=true
- Catálogo de neuronas: https://huggingface.co/datasets/bubskee/qwen3.5-4b-neuron-catalog
- Lentes R/J++: https://huggingface.co/bubskee/qwen3.5-4b-r-jpp-lenses
- O-lenses: https://huggingface.co/bubskee/qwen3.5-4b-o-lenses
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
