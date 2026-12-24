# cyttic/exp42-ctc-b1-pinkasreal-k6p-seed43

## Resumen

`cyttic/exp42-ctc-b1-pinkasreal-k6p-seed43` es un modelo de reconocimiento de texto manuscrito (HWR) entrenado mediante CTC (Connectionist Temporal Classification) sobre el dataset Pinkas, una coleccion de manuscritos historicos hebreos. Lo desarrolla el usuario `cyttic` y se publica con la finalidad de documentar experimentos de lectura automatica de paginas manuscritas reales.

Se trata de un modelo pequeno (87.279.756 parametros) entrenado desde cero y ajustado sobre 136 lineas reales del dataset Pinkas correspondientes a 6 paginas de adaptacion. El repositorio incluye los pesos (safetensors), resultados de evaluacion, predicciones del conjunto de desarrollo y el log de entrenamiento, lo que lo convierte en un artefacto de trazabilidad experimental mas que en un modelo listo para produccion.

Su relevancia es acotada: no es un modelo generalista, sino una corrida concreta (identificador `b1_k6_s43`, semilla 43) dentro de la serie experimental `exp42`. Sirve para reproducir o auditar experimentos de reconocimiento de escritura historica, y su licencia no comercial restringe usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto con decodificacion CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de un "vit CTC reader" entrenado desde cero ("finetune from scratch") sobre 136 lineas reales de Pinkas precedentes de 6 paginas de adaptacion, con semilla 43. El termino "vit" sugiere un backbone de tipo Vision Transformer acoplado a una cabeza de clasificacion temporal con perdida CTC, pero no se detallan la configuracion de capas, resolucion de entrada ni dimensiones internas.

Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo, 2019), publicado bajo CC-BY-4.0. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas como RLHF o DPO, que ademas no se aplican habitualmente en tareas de reconocimiento optico de escritura. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas), con contraste estirado ("contrast-stretched") y decodificacion greedy.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre manuscritos historicos del dataset Pinkas.
- Transduccion secuencia a secuencia mediante decodificacion CTC greedy.
- Lectura de imagenes con contraste estirado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad de generacion de texto libre, codigo, matematicas ni vision general.
- Sin capacidades multilingues documentadas; el ambito declarado es la escritura del corpus Pinkas.

## Casos de uso

- Investigacion academica en paleografia: el modelo permite reproducir y comparar experimentos de lectura automatica de textos manuscritos hebreos historicos con resultados de CER y WER documentados.
- Auditoria de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sirve para verificar la trazabilidad de una corrida concreta (semilla 43, 6 paginas de adaptacion).
- Linea base para fine-tuning posterior: sus 87,3 millones de parametros encajan en una GPU de consumo, por lo que puede usarse como punto de partida en experimentos de adaptacion sobre conjuntos similares.
- Prototipado de transcripcion en proyectos de humanidades digitales, siempre que el uso sea no comercial y conforme a la licencia.
- Validacion de metricas en revisiones de articulos tecnicos sobre reconocimiento de escritura historica.
- Pruebas de robustez: los datos de desarrollo con contraste estirado permiten evaluar la sensibilidad del modelo a variaciones de preprocesado.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre el conjunto de desarrollo propio (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.5367 |
| WER (Word Error Rate) | 1.0396 |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos comparables (MMLU, HumanEval u otros). El CER del 53,67 % y el WER superior al 100 % indican un rendimiento muy bajo para uso practico, coherente con un entrenamiento desde cero sobre solo 136 lineas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 32 bits: aproximadamente 350 MB solo de pesos, mas activaciones y memoria del framework; apto para cualquier GPU de consumo.
- VRAM estimada en 16 bits: aproximadamente 175 MB de pesos; escapable incluso a CPU mediante dependencias de PyTorch o ONNX.
- GPUs recomendadas: una RTX 3060 o superior es mas que suficiente; tambien funciona en A100 o H100 si se integra en un pipeline mayor.
- Cabe en cualquier GPU de consumo actual y en CPUs modernas para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch con los pesos safetensors; no se documentan versiones GGUF, ONNX ni soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables directos en la informacion proporcionada; dentro del propio repositorio solo se referencia esta corrida `exp42-ctc-b1-pinkasreal-k6p-seed43`.

## Limitaciones y advertencias

- Rendimiento muy bajo en evaluacion: CER de 0,5367 y WER de 1,0396 sobre 108 lineas de desarrollo, con preprocesado especifico de contraste estirado.
- Entrenado desde cero sobre unicamente 136 lineas de 6 paginas, lo que sugiere un sobreajuste severo y generalizacion escasa.
- Sin documentacion sobre sesgos, idiomas cubiertos ni comportamiento fuera del dominio Pinkas.
- La licencia CC-BY-NC-SA-4.0 prohibe el uso comercial y exige compartir igual con atribucion; conviene revisarla antes de cualquier despliegue.
- Al empaquetarse bajo la modalidad de adaptacion (6 paginas) no se puede asumir que el modelo mantenga capacidades del backbone original.
- No se documenta ningun tipo de cuantizacion ni pipeline de Hugging Face asociado; el campo `pipeline` aparece como no disponible.
- Riesgo de alucinacion no medido; en tareas CTC la salida es una transcripcion, pero sin datos de calibracion no puede descartarse un mal comportamiento fuera de dominio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0): no disponible como URL directa en la informacion proporcionada.
