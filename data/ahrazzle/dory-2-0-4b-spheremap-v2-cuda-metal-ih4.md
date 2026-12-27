# ahrazzle/Dory-2.0-4B-SphereMap-v2-CUDA-Metal-IH4

## Resumen

Dory 2.0 4B SphereMap v2 (CUDA/Metal IH-4) es un checkpoint cuantizado y empaquetado del modelo base NVIDIA Nemotron Labs Dory 2.0 4B (BF16), publicado por el usuario ahrazzle en Hugging Face. No es un modelo entrenado desde cero, sino una reempaquetación orientada a inferencia local que comprime los pesos del mixer en dos flujos de bytes IH-4 por cada grupo de 64 pesos, con una recurrencia entera corta y una transformada de Hadamard de 64 puntos, y que compila un bloque recurrente compartido que se ejecuta cuatro veces por defecto.

El objetivo es permitir la generacion de texto en GPU de consumo (probado en una RTX 3080 de 8 GiB) con un peso empaquetado de 2,64 GiB frente a los 7,67 GiB del checkpoint BF16 original, manteniendo los pesos empaquetados entre llamadas y decodificando una proyeccion cada vez a BF16. La logica logica declara 4.116.202.816 parametros repartidos en 774 tensores, aunque los metadatos del Hub informan de 2.605.645.120 parametros en los pesos completos, por lo que conviene no confundir ambos conteos.

Es relevante ahora porque ilustra una linea de trabajo emergente: cuantizacion agresiva especifica de arquitectura (transformada de Hadamard sobre 231 proyecciones del mixer, 4,25 bits por peso incluidas escalas) acompanada de kernels Triton propios y de un protocolo de evaluacion reproducible. El unico idioma declarado es el ingles y la licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (checkpoint derivado de NVIDIA Nemotron Labs Dory 2.0 4B; el autor describe un bloque recurrente compartido que se ejecuta cuatro veces por defecto y 231 proyecciones del mixer) |
| Parametros totales | 4.116.202.816 parametros logicos en 774 tensores (metadatos del Hub: 2.605.645.120) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixer: TFP6 IH-4, 4,25 bits por peso incluidas escalas; embeddings y proyeccion de salida: enteros con signo de 8 bits, 8,25 bits por peso incluidas escalas; 541 tensores BF16 preservados |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (otra) |
| Formato de pesos | safetensors empaquetado (payload de 2.833.709.696 bytes, 2,639 GiB), cargador propio `dory_spheremap.py` con ruta CUDA/Triton y decodificador de referencia en CPU |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base, solo el proceso de empaquetado y evaluacion realizado por ahrazzle. El desarrollo es un derivado cuantizado de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (revision NVIDIA `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`). El reparto de pesos declarado es el siguiente: 3.144.548.352 pesos en las 231 proyecciones del mixer en formato TFP6 IH-4, 805.306.368 pesos en embeddings y proyeccion de salida en int8 con signo, y 166.348.096 parametros preservados en 541 tensores BF16.

El esquema de cuantizacion divide cada grupo de 64 pesos del mixer en dos flujos de bytes IH-4. Una recurrencia entera corta reconstruye cuatro codigos con signo por paso a partir de un estado grueso y cuatro ajustes de dos bits. Las 231 proyecciones del mixer aplican una transformada de Hadamard de 64 puntos, y el decodificador aplica la inversa a los codigos enteros antes del escalado y la conversion a BF16. El cargador decodifica las filas de tokens en uso de los embeddings W8 y la salida en lotes de 8.192 filas de vocabulario. El autor advierte de que, en un test con pesos uniformes, INT4 uniforme supera a ambos disenos IH-4, y que las ganancias sobre los pesos reales de Dory dependen de su distribucion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiquetas `conversational` y `text-generation`).
- Inferencia local con bloque recurrente compartido ejecutado cuatro veces por defecto, lo que reduce el numero de pesos distintos que hay que decodificar por token.
- Decodificacion de pesos bajo demanda: solo se reconstruye a BF16 la proyeccion que se va a usar en cada llamada, manteniendo el resto empaquetado.
- Ruta CUDA con kernel Triton y decodificador de referencia en CPU (`--device cpu`).
- Pasa una prueba codiciosa de tres prompts: una operacion aritmetica, una funcion en Python y una apertura en prosa (el criterio es que aparezca el numero esperado, la primera linea de codigo y diversidad basica de palabras).
- Soporte de tool calling, modo pensamiento, vision, audio y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con 2,64 GiB de payload empaquetado y un pico medido de 3.443 MiB de memoria de placa en una RTX 3080 de 8 GiB, el modelo cabe en tarjetas de gama media para generacion de texto offline.
- Prototipado de tecnicas de cuantizacion: el repositorio incluye el manifiesto de SQNR por tensor (media 22,5452 dB, minimo 21,9192 dB), el protocolo de evaluacion y el recibo de NVML, lo que permite reproducir y comparar variantes (SphereMap v2, Tier 1/Tier 2, CrystalSpec v2).
- Experimentos de eficiencia energetica: el autor mide 16,15 J por token generado y 0,0619 tokens por julio con un muestreo NVML a 99,11 Hz, util para estudios de consumo en portatiles.
- Investigacion sobre transformadas de Hadamard y recurrencias enteras en cuantizacion, aplicadas aqui a las 231 proyecciones del mixer de un modelo de 4B.
- Generacion de pequeños fragmentos de codigo y prosa en ingles: la prueba codiciosa valida una funcion Python y una apertura de texto, lo que sirve para tareas de autocompletado o pruebas de humo en pipelines.
- Evaluacion de fidelidad respecto al modelo BF16: con un top-1 de acuerdo del 73,88 % frente a CrystalSpec v2 y un KL de 0,185749 nats/token, se pueden construir comparativas de deriva de logits entre formatos de empaquetado.
- Despliegue en entornos con memoria muy limitada mediante el decodificador de referencia en CPU, aunque la latencia en CPU no esta documentada.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3080 de 8 GiB, sobre 245 tokens evaluados en cuatro pasajes, con presupuesto de cuatro iteraciones del bloque recurrente:

| Metrica | Valor |
|---|---:|
| Tokens evaluados | 245 |
| Perplejidad Dory (Tier 2) | 29,4214 |
| NLL media Dory (nats) | 3,381722 |
| Perplejidad CrystalSpec v2 | 27,1378 |
| Delta de perplejidad frente a CrystalSpec v2 | +2,2836 |
| Acuerdo top-1 con CrystalSpec v2 | 73,88 % |
| KL respecto a CrystalSpec v2 (nats/token) | 0,185749 |
| Acuerdo top-1 Tier 1 / Tier 2 | 59,18 % |
| RMSE de logits Tier 1 / Tier 2 | 1,670832 |
| Prueba codiciosa (matematicas, codigo, prosa) | pasa, pasa, pasa |
| Throughput con prefill incluido (tok/s) | 4,930 |
| Asignacion PyTorch residente (MiB) | 2.702,450 |
| Pico de asignacion PyTorch (MiB) | 2.854,037 |
| Pico de memoria de placa muestreada (MiB) | 3.443,188 |
| Logits no finitos | 0 |

Perfil de consumo (telemetria provisional no controlada en portatil, segun el autor):

| Magnitud | Generacion codiciosa |
|---|---:|
| Frecuencia de muestreo NVML (Hz) | 99,11 |
| Potencia media de placa (W) | 79,635 |
| Energia por token generado (J/tok) | 16,15339 |
| Tokens por julio | 0,06191 |
| Energia de la ejecucion (Wh) | 0,215379 |
| Temperatura pico de GPU (grados C) | 72,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso empaquetado ocupa 2,639 GiB (2.833.709.696 bytes); la ejecucion medida reserva 2.702 MiB residentes y 2.854 MiB de pico en PyTorch, con 3.443 MiB de pico en placa.
- Cabe en GPU de consumo: si, validado en RTX 3080 de 8 GiB; por el pico de 3,4 GiB deberia caber en tarjetas de 4-6 GiB con margen, aunque no se aportan mediciones en esa clase.
- GPU recomendadas: el autor solo documenta RTX 3080 de 8 GiB. El titulo del checkpoint menciona tambien ruta Metal, si bien no se aportan cifras para Apple Silicon.
- Requisitos de software: PyTorch, Transformers y safetensors; la ruta CUDA anade Triton; el decodificador de referencia funciona en CPU con `--device cpu`.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa la libreria `custom-cuda` y un cargador propio (`python3 -I -B dory_spheremap.py . --device cuda --prompt ...`).
- Latencia y throughput: 4,930 tokens/s incluyendo el prefill del prompt en la RTX 3080; 79,635 W de potencia media y 16,15339 J por token generado en el perfil de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Dory 2.0 4B SphereMap v2 Tier 2 (este checkpoint) | 4.116.202.816 logicos (2.605.645.120 segun el Hub) | No disponible | 2.639 GiB empaquetado | OpenMDW 1.1 | Perplejidad 29,4214; 4,93 tok/s en RTX 3080 |
| Dory 2.0 4B SphereMap v2 CrystalSpec v2 | No disponible | No disponible | 3.266.815.232 bytes (413,04 MiB mas que Tier 2) | No disponible | Perplejidad 27,1378; incluye una adaptacion fusionada |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 | No disponible | No disponible | 7,667 GiB | No disponible | No se reportan cifras en esta ficha |
| SphereMap v2 Tier 1 | Mismo modelo base | No disponible | No disponible | No disponible | Acuerdo top-1 del 59,18 % con Tier 2; RMSE de logits 1,670832 |

## Limitaciones y advertencias

- Solo soporta ingles; no hay idiomas adicionales declarados.
- La perplejidad empeora 2,2836 puntos frente a CrystalSpec v2, y el acuerdo top-1 con tier 1 baja al 59,18 %, lo que indica deriva numerica apreciable entre formatos.
- El SQNR medio es de 22,5452 dB y el minimo de 21,9192 dB: la calidad de reconstruccion es heterogenea entre tensores.
- El propio autor advierte de que, con pesos uniformes, INT4 uniforme supera a IH-4; la ventaja del esquema depende de la distribucion real de pesos.
- El certificado de cotas en punto fijo (Q15.16) solo se aplica a la fuente BF16 y verifica el reparto de dos coordenadas; Tier 2 rota todas las proyecciones descendentes y no usa ese reparto, por lo que el certificado es material de referencia.
- Las cifras de energia provienen de telemetria no controlada en un portatil (estado termico, temperatura ambiente, curva de ventilador y limites dinamicos de potencia) y el autor no las presenta como una afirmacion de eficiencia.
- El checkpoint tiene 0 descargas y 0 likes, por lo que no existen validaciones de terceros; conviene tratarlo como artefacto experimental.
- La licencia es OpenMDW 1.1, no Apache 2.0 ni MIT: deben revisarse las condiciones antes de uso comercial y, ademas, hay que respetar la licencia del modelo base de NVIDIA.
- La longitud de contexto no esta documentada, lo que impide planificar escenarios de conversaciones largas o recuperacion sobre documentos extensos.
- Requiere codigo de confianza propia (`python3 -I -B dory_spheremap.py`), no un runtime estandar; el despliegue en produccion exige auditar el cargador y los kernels Triton.
- La memoria exige GPU con al menos 4 GiB en el camino CUDA; en reproduccion, el pico de placa medido fue de 3.443 MiB.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v2-CUDA-Metal-IH4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante CrystalSpec v2: https://huggingface.co/ahrazzle/Dory-2.0-4B-CrystalSpec-v2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Cargador y kernel Triton: `./dory_spheremap.py` en el repositorio del modelo
- Certificado en punto fijo: `./ane_q15_16_certificate.json` en el repositorio del modelo
- Protocolo de evaluacion: `./eval_protocol.json` en el repositorio del modelo
- Recibo de NVML: `./eval_nvml_receipt.json` en el repositorio del modelo
- No disponible: papers, blogs, repositorios de codigo independientes y demos
