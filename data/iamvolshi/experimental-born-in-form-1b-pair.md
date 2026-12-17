# iamVOLSHi/experimental-born-in-form-1b-pair

## Resumen

Experimental: Born-in-Form 1B Pair es un repositorio de investigación publicado por Darren Hall (iamVOLSHi) que contiene dos entrenamientos paralelos de un modelo de lenguaje de aproximadamente 1.000 millones de parámetros, con idéntica configuración, datos y semillas, pero distinta parametrización. Uno es un transformer denso convencional y el otro se entrena desde cero en una forma derivada propietaria ("born-in-form"), sin modelo donante. El objetivo del experimento es comparar el rendimiento de ambas parametrizaciones bajo condiciones controladas.

El modelo se entrena sobre WikiText-103 con el tokenizador de GPT-2, 131.072 tokens de entrenamiento en 128 pasos y una ventana de contexto de 512 tokens. La configuración es de anchura 5.484, 2 capas, 4 cabezas de atención y vocabulario de 50.257 tokens, con la mayor parte de los parámetros concentrados en el embedding atado. La relevancia de este lanzamiento es metodológica: no es un modelo listo para producción, sino una prueba reproducible sobre parametrización y tamaño efectivo de pesos.

El autor advierte explícitamente de que se trata de modelos base sin ajuste conversacional, con entrenamiento muy corto, y de que la comparación de calidad a pleno entrenamiento queda abierta. Los bundles publicados son paquetes ZIP con código de inferencia, no pesos en formatos estándar como safetensors o GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (variante "born-in-form" derivada) |
| Parámetros totales | 1.000.352.892 coeficientes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | volshi-experimental-testing (license: other) |
| Formato de pesos | Bundles ZIP con código fuente de inferencia (no safetensors ni GGUF) |

Otros datos de configuración: anchura 5.484, 2 capas, 4 cabezas de atención, vocabulario 50.257 (tokenizador GPT-2), embedding atado. Tamaño del repositorio: 0,7 GB.

## Arquitectura y entrenamiento

El repositorio incluye dos entrenamientos independientes con la misma configuración, los mismos datos y las mismas semillas (11 y 29), diferenciados únicamente por la parametrización: un modelo denso ordinario y un modelo entrenado desde cero en la forma derivada del autor. No se emplea ningún modelo donante. La arquitectura es un transformer de 2 capas con anchura 5.484 y 4 cabezas, donde la mayor parte de los parámetros reside en el embedding atado, lo que explica que el total supere los 1.000 millones de coeficientes pese a la profundidad reducida.

El entrenamiento se realizó sobre WikiText-103 con el tokenizador de GPT-2, 131.072 tokens y 128 pasos. El modelo denso usó autocast en bf16; la configuración de la forma derivada indica que no se empleó autocast. La pérdida se mide en nats/token sobre un prefijo fijo de validación de 4.096 tokens de WikiText-103. No se documenta RLHF, DPO ni ninguna etapa de ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en modo greedy mediante el script `run_both.py`.
- Modelos base sin ajuste conversacional: completan texto, no mantienen instrucciones ni diálogo.
- Capacidad multilingüe: no disponible (no se documenta).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Capacidad especial: comparación lado a lado entre parametrización densa y forma derivada con la misma semilla y el mismo prompt.

## Casos de uso

- Reproducción de experimentos de parametrización: el repositorio permite ejecutar ambos modelos con la misma semilla y prompt para comparar salidas y pérdidas de validación en condiciones idénticas.
- Investigación sobre tamaño efectivo de pesos: los bundles de forma derivada ocupan 363.794.316 bytes frente a 4.002.932.123 bytes del denso, lo que permite estudiar la relación entre tamaño en disco y pérdida de validación.
- Docencia y divulgación sobre entrenamiento de transformers: la configuración mínima (2 capas, 128 pasos, 131.072 tokens) facilita explicar el ciclo completo de entrenamiento e inferencia con recursos modestos.
- Validación de pipelines de inferencia: `run_both.py` extrae cada bundle a una carpeta temporal, carga el modelo y genera de forma greedy, sirviendo como banco de pruebas para herramientas de carga de pesos personalizadas.
- Estudio de estabilidad entre semillas: las semillas 11 y 29 permiten medir la varianza de la pérdida (10,206 frente a 10,274 en denso; 7,946 frente a 7,973 en forma derivada).
- Base para experimentos de continuación de entrenamiento: al ser modelos base con contexto de 512 tokens, pueden usarse como punto de partida para probar esquemas de entrenamiento adicionales sobre WikiText-103.

## Benchmarks y rendimiento

Los únicos datos publicados son las pérdidas de validación en nats/token sobre un prefijo fijo de 4.096 tokens de WikiText-103:

| Semilla | Bytes denso | Pérdida denso | Bytes forma derivada | Pérdida forma derivada |
|---|---:|---:|---:|---:|
| 11 | 4.002.932.123 | 10,206077 | 363.794.316 (original sellado) | 7,945975 |
| 29 | 4.002.932.123 | 10,273971 | 363.794.316 (original sellado) | 7,972770 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor señala que el gemelo denso estaba subentrenado con 131.072 tokens, por lo que parte de la diferencia de calidad refleja ese hecho, y que la comparación de calidad a pleno entrenamiento sigue abierta. Los ZIP públicos de la forma derivada están reempaquetados sin módulos fuente innecesarios, por lo que sus tamaños y hashes difieren de los originales sellados, aunque el contenido de los registros no cambia.

## Requisitos de hardware

- RAM: 16 GB o más, según indica el autor.
- GPU: recomendada; la ejecución en CPU será lenta.
- VRAM estimada: no disponible de forma explícita. Con 1.000.352.892 coeficientes, en bf16 serían aproximadamente 2 GB de pesos; el bundle denso en disco ocupa unos 4 GB y el de forma derivada unos 364 MB.
- GPU concretas recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: únicamente el runner propio `run_both.py` con `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

Comando de ejemplo documentado:

```bash
pip install -r requirements.txt
python run_both.py --seed 11 --prompt "The future of artificial intelligence is" --tokens 60
```

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación interna es entre el modelo denso y el de forma derivada del propio repositorio:

| Modelo | Parámetros | Contexto | Pérdida validación (semilla 11) | Licencia |
|---|---|---|---|---|
| Denso 1B | 1.000.352.892 | 512 | 10,206077 nats/token | volshi-experimental-testing |
| Born-in-form 1B | 1.000.352.892 | 512 | 7,945975 nats/token | volshi-experimental-testing |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y no está pensado para uso en producción.
- Modelos base sin ajuste conversacional: se esperan completaciones toscas y no siguen instrucciones.
- Entrenamiento muy corto: 131.072 tokens y 128 pasos; el gemelo denso está subentrenado, lo que sesga la comparación de calidad.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados; el entrenamiento con WikiText-103 y tokenizador GPT-2 sugiere predominio del inglés, aunque no se confirma.
- Licencia `volshi-experimental-testing` (license: other): permiso de pruebas experimentales; no se documentan condiciones de uso comercial, por lo que debe consultarse `LICENSE.txt` antes de cualquier uso.
- Formato de distribución no estándar: bundles ZIP con código fuente en lugar de safetensors o GGUF, lo que impide usarlos directamente con servidores de inferencia habituales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Los tamaños y hashes de los ZIP públicos no coinciden con los originales sellados por el reempaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/iamVOLSHi/experimental-born-in-form-1b-pair
- Archivos citados en la model card: `born-in-form-1b-seed11.zip`, `born-in-form-1b-seed29.zip`, `dense-1b-seed11.zip`, `dense-1b-seed29.zip`, `run_both.py`, `requirements.txt`, `ladder-results-full.csv`, `LICENSE.txt` (disponibles en el repositorio de Hugging Face).
