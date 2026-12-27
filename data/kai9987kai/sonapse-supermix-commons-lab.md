# Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab

## Resumen

SONAPSE-SUPERMIX-Commons-Lab es un experimento reproducible de generacion de texto a nivel de byte desarrollado por el usuario Kai9987kai. No es un modelo de lenguaje en el sentido habitual: se trata de una GRU (unidad recurrente con puertas) de 80.544 parametros y anchura 96, con pesos atados entre entrada y salida, entrenada sobre ejemplos sinteticos originales ("arm C", semilla 7) durante 32 actualizaciones con AdamW y 32.768 bytes objetivo. Su proposito es servir de banco de pruebas numerico, demostracion educativa y caso de inferencia minima en CPU, no de generador util de texto.

El paquete se distribuye con cuatro representaciones del mismo modelo (FP32, INT8, INT4 y precision mixta) en un formato propio llamado COMMONS1, junto con un lector en Python y un HTML autonomo denominado Commons-Lab.html que permite ejecutar inferencia sin conexion en Chrome o Edge. La propuesta relevante ahora es metodologica: demuestra un flujo completo de entrenamiento, cuantizacion y verificacion de trazas de ejecucion (worker del navegador y CPU) en un espacio de Hugging Face con solo 0,0 GB de repositorio.

El autor es explicito sobre el alcance: los archivos estan pensados para pruebas numericas, inferencia compacta y educacion, y advierte de que el modelo puede producir UTF-8 invalido, repeticiones y fragmentos. Recomienda evitar su uso para fines factuales o instruccionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU byte-level con pesos atados (tied) |
| Parametros totales | 80.544 (anchura 96) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 y precision mixta |
| Idiomas soportados | Ingles (etiqueta del repositorio; el entrenamiento usa ejemplos sinteticos) |
| Licencia | No disponible |
| Formato de pesos | Formato propietario COMMONS1 (.commons) |

## Arquitectura y entrenamiento

La arquitectura es una GRU recurrentemente escalar de 80.544 parametros con anchura oculta de 96 y proyeccion de entrada/salida atada. Opera a nivel de byte, sin tokenizador, lo que simplifica la experimentacion numerica pero afecta negativamente a la calidad lingüistica. El modelo concreto corresponde a la variante "arm C at seed 7" del estudio original y se entreno con un fixture corto: 32 actualizaciones de AdamW sobre 32.768 bytes objetivo, generados a partir de ejemplos sinteticos originales, no de corpus reales.

El autor documenta un estudio sellado comparando la politica adaptativa C frente a un muestreo uniforme B sobre tres fuentes reales. La variante C obtuvo 2,98841 bits por byte macro medios frente a 2,98299 de B (menor es mejor); C gano dos de cinco pares en un split. El propio autor concluye que el muestreo uniforme sigue siendo la referencia en ese presupuesto y aclara que la ejecucion en vivo posterior usa sondas de entrenamiento repetidas, separadas del panel sellado. No hay rastros de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generacion de texto a nivel de byte: emite secuencias de bytes, no tokens, con la posibilidad de producir UTF-8 invalido.
- Inferencia en CPU: los cuatro formatos estan disenados para ejecutarse en hardware minimo.
- Cuantizacion comparativa: permite validar numericamente FP32, INT8, INT4 y precision mixta sobre el mismo modelo.
- Reproduccion y verificacion: scripts `tools/verify_source.py` y `tools/recheck.py` para comprobar trazas y ficheros publicados.
- Ejecucion offline en navegador mediante Commons-Lab.html (Chrome y Edge).
- Renderizado probabilistico: muestra probabilidades por byte, intervalos de muestreo y elecciones de replay, segun la guia LIVE.md.
- No dispone de: tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio, modo thinking ni multilingue real.

## Casos de uso

- Docencia de modelos de lenguaje a nivel de byte: permite mostrar de forma tangible como una GRU predice probabilidades de bytes y como se realiza el muestreo, con la guia LIVE.md como articulo de apoyo.
- Pruebas numericas de cuantizacion: comparar la salida de FP32, INT8, INT4 y precision mixta sobre el mismo modelo y los mismos bytes de entrada para validar pipelines de cuantizacion.
- Inferencia minima en CPU embarcada: el paquete INT4 ocupa 46.405 bytes, apto para validar cadenas de ejecucion en dispositivos sin GPU.
- Verificacion de integridad de releases: los checksums SHA256 publicados y los scripts de recheck permiten auditar la reproducibilidad del paquete y de las trazas.
- Prototipado de interfaces de visualizacion de probabilidades: Commons-Lab.html sirve como base para experimentar con representaciones de distribuciones por byte y elecciones de muestreo.
- Entrenamiento en navegador como modulo educativo: el Space asociado entrena un modelo de anchura 24 desde cero dentro de un worker del navegador, util en talleres, cursos y demos sin instalacion.

## Benchmarks y rendimiento

| Metrica | Modelo (arm C) | Referencia (equal B) |
|---|---|---|
| Bits macro por byte medios | 2,98841 | 2,98299 |
| Pares ganados (1 split) | 2 de 5 | 3 de 5 |

No se han publicado resultados de benchmarks en la informacion disponible. Los valores anteriores corresponden al estudio sellado comparando politicas de muestreo sobre tres fuentes reales, no a tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: despreciable. El modelo FP32 ocupa 322.969 bytes en disco; INT8, 86.389; INT4, 46.405; precision mixta, 58.742.
- GPU recomendadas: no se necesita GPU. Funciona en CPU y en navegador Chrome o Edge.
- Cabe en cualquier GPU consumer: si, y tambien en CPU sin aceleracion, dado el tamano de decenas de kilobytes.
- Opciones de despliegue: runtimes propios del formato COMMONS1 (lector en Python en source/commons_lab/portable.py) y ejecucion offline en Commons-Lab.html. No se ha documentado soporte de vLLM, llama.cpp, Ollama ni TGI; el autor indica explicitamente que el formato personalizado requiere el runtime suministrado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Uso previsto |
|---|---|---|---|---|---|
| SONAPSE-SUPERMIX-Commons-Lab | 80.544 (GRU) | No disponible | No disponible | COMMONS1 (.commons) | Pruebas numericas y docencia |
| Modelos de character-level GRU/LSTM (implementaciones tipo char-rnn) | Tipicamente decenas de miles a pocos millones | No disponible | Variable segun autor | Pesos propios o safetensors | Docencia y experimentacion |
| karpathy/tinyllamas-style tiny LMs | ~15M+ | Limitado por configuracion | Variable | safetensors | Demos y prototipos educativos |
| GPT-2 124M | 124M | 1.024 | MIT (segun el repositorio original) | safetensors con runtime estandar | Generacion de texto general |

No se han encontrado en la informacion disponible modelos comparables publicados bajo la misma formulacion byte-level + cuantizacion integrada. Los tres alternativas de la tabla son referencias de categoria, no comparaciones directas.

## Limitaciones y advertencias

- Calidad linguistica minima: el autor avisa de que la salida puede contener UTF-8 invalido, repeticiones y fragmentos.
- El autor desaconseja explicitamente su uso factual e instructivo; debe evitarse en aplicaciones orientadas a usuarios finales.
- Entrenamiento extremadamente corto (32 actualizaciones, 32.768 bytes), por lo que no puede generalizar conocimiento.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni redistribucion. Verificar antes de cualquier despliegue.
- Formato de pesos propietario COMMONS1: no es interoperable con safetensors ni GGUF; requiere el runtime incluido.
- Alcance limitado al ingles segun la etiqueta del repositorio, aunque de facto genera a nivel de byte.
- El estudio comparativo C frente a B no muestra dominio de C; el propio autor indica que el muestreo uniforme es la referencia. El estudio en vivo es independiente del panel sellado.
- Los datos reales de entrenamiento, los diarios privados y los pesos del modelo entrenado sobre datos reales no estan incluidos; solo se publican fixtures sinteticos.
- Repositorio sin descargas ni likes en el momento de la ficha, lo que reduce la evidencia externa disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab
- Space de entrenamiento en navegador: https://huggingface.co/spaces/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab
- Release ZIP (v1.0.0): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/SONAPSE-SUPERMIX-COMMONS-source.zip
- Checksum SHA256 del ZIP: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/SONAPSE-SUPERMIX-COMMONS-source.zip.sha256
- Checksums de release: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/SHA256SUMS.txt
- Workbench HTML: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/Commons-Lab.html
- Guia LIVE.md: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/docs/LIVE.md
- Data card: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/DATA_CARD.md
- Results: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/RESULTS.md
- Model card interno: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/MODEL_CARD.md
- Notices: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/THIRD_PARTY_NOTICES.md
- Lector Python del formato COMMONS1: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/commons_lab/portable.py
- Arbol de codigo fuente: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/tree/v1.0.0/source
- Traza del worker en navegador: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/demo/live-worker.json
- Traza CPU: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/blob/v1.0.0/source/demo/live-cpu.json
- Pesos: FP32 https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/C-7-fp32.commons — INT8 https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/C-7-int8.commons — INT4 https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/C-7-int4.commons — mixto https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-Commons-Lab/resolve/v1.0.0/C-7-mixed.commons
- GitHub: https://github.com/kai9987kai/SONAPSE-SUPERMIX-Commons-Lab
- GitLab: https://gitlab.com/kai9987kai/SONAPSE-SUPERMIX-Commons-Lab
