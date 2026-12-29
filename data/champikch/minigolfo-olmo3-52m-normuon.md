# Champikch/minigolfo-olmo3-52m-normuon

## Resumen

`minigolfo-olmo3-52m-normuon` es un modelo de lenguaje causal denso de 51,7 M de parámetros entrenado desde cero por Champikch para la categoría Minigolfo del proyecto Parámetro Golfo (CervantesLabs). Implementa la arquitectura `Olmo3ForCausalLM` nativa de `transformers`, por lo que se carga sin `auto_map` ni `trust_remote_code`.

El modelo está orientado a las lenguas peninsulares del Estado español (castellano, catalán, gallego y euskera) y se ha entrenado con 844,8 M tokens del dataset `rubenfb23/parametro-golfo-train` usando un optimizador experimental híbrido NorMuon (NS5 con normalización por fila) para las matrices 2D y AdamW para embeddings y normas.

Su relevancia radica en que permite reproducir de principio a fin el entrenamiento de un LM multilingüe pequeño con un presupuesto de cómputo explícito (`F_tri + NS5 = 2,995e17 FLOPs`), útil como banco de pruebas de optimizadores y tokenizadores en un rango de tamaño que se puede entrenar en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Olmo3ForCausalLM` (Transformer causal denso, 12 capas, `d=512`, `ff=1920`, GQA 8/2, QK-Norm, SwiGLU, embeddings compartidos) |
| Parametros totales | 51.662.848 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Modelo Transformer causal denso de 12 capas con dimensión de modelo 512 y feed-forward de 1920, usando atención con GQA de ratio 8/2 (8 cabezas de consulta y 2 de clave/valor), QK-Norm, activación SwiGLU y embeddings de entrada y salida compartidos. La implementación es la nativa de `Olmo3ForCausalLM` en `transformers`, lo que garantiza compatibilidad sin código remoto.

El entrenamiento se realizó desde cero sobre 844.800 filas del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), equivalentes a 844,8 M tokens con contexto de 1.000 tokens. El optimizador combina NorMuon (variante NS5 con normalización por fila) en matrices 2D ocultas y AdamW en embeddings y parámetros de norma, con recorte de gradiente desacoplado. El coste de cómputo declarado es `F_tri = 2,929e17` FLOPs (`6ND = 2,619e17`, `NS5 = 6,544e15`, total `2,995e17 ≤ 3,0e17`). El tokenizador es `spanislm-16k-baseline` (vocabulario de 16.000 tokens). No se indica uso de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en contexto corto (1.000 tokens).
- Modelado de lenguaje en castellano, catalán, gallego y euskera, con tokenizador compartido.
- Evaluación específica en calidad de modelado por bits-per-byte (BPB) sobre texto retenido en las cuatro lenguas.
- Uso como base para fine-tuning en tareas de clasificación o generación corta.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre optimizadores: reproduce las curvas de BPB por checkpoint (`ck_010` a `ck_100`) para comparar NorMuon frente a AdamW con un presupuesto fijo de 3,0e17 FLOPs.
- Experimentación con tokenizadores: al usar `spanislm-16k-baseline`, permite medir el impacto de un vocabulario de 16.000 tokens en las cuatro lenguas peninsulares.
- Fine-tuning ligero en GPU de consumo: los 51,7 M de parámetros permiten ajustar el modelo por parámetros completos en una RTX 3060 o similar para tareas acotadas de generación de texto.
- Prototipado de modelos multilingües del Estado español: base rápida para validar pipelines de datos y evaluación BPB antes de escalar a modelos mayores.
- Ablaciones de arquitectura (GQA 8/2, QK-Norm, SwiGLU): al ser nativo en `transformers`, se pueden modificar configuraciones y reentrenar con bajo presupuesto.
- Educación y reproducción: sirve como referencia didáctica de receta completa (dataset, optimizador, tokenizador y presupuesto de cómputo documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.). La única métrica disponible es la perplejidad expresada como BPB sobre el conjunto retenido `spanislm_bpb_heldout` v1.2:

| Checkpoint | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 84,5 M | 1,2148 | 1,3715 | 1,4372 | 1,5819 | 1,3640 |
| `ck_025` | 211,2 M | 1,1195 | 1,2634 | 1,3230 | 1,4584 | 1,2567 |
| `ck_050` | 422,4 M | 1,0574 | 1,1884 | 1,2441 | 1,3717 | 1,1838 |
| `ck_075` | 633,6 M | 1,0071 | 1,1245 | 1,1842 | 1,2991 | 1,1244 |
| `ck_100` | 844,8 M | 0,9822 | 1,0945 | 1,1539 | 1,2621 | **1,0950** |

No hay comparativa con modelos de referencia en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en el rango de unos pocos cientos de MB en fp32 para los 51,7 M de parámetros, y menos aún en fp16/bf16. El repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 10xx/16xx en fp16 o RTX 20xx en adelante. Por tamaño, también es viable en Apple Silicon y en CPU.
- Cabe en GPU de consumo: sí, incluidas RTX 3060, RTX 4060, RTX 4090, etc., actuando el cuello de botella en la carga de librerías, no en el modelo.
- Despliegue: `transformers` es la vía documentada. Al ser `Olmo3ForCausalLM` nativo, es compatible con ecosistemas que soporten ese tipo (potencialmente vLLM o TGI, sin confirmación explícita en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Contexto muy limitado: 1.000 tokens de entrenamiento, insuficiente para tareas con ventanas largas o documentos extensos.
- Capacidad reducida por tamaño: 51,7 M de parámetros implican una calidad de generación claramente por debajo de modelos de miles de millones; útil sobre todo para experimentación y tareas acotadas.
- BPB más alta en euskera (1,2621) y gallego (1,1539) que en castellano (0,9822) al final del entrenamiento, lo que indica un modelado desigual entre lenguas.
- Sin datos sobre sesgos, alucinación ni evaluación de seguridad; se recomienda cautela en aplicaciones expuestas a usuarios.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad por la escalabilidad limitada del modelo.
- Repositorio recién creado (descargas y likes a 0), sin señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Champikch/minigolfo-olmo3-52m-normuon
- Proyecto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
