# emilioferrara/owmi

## Resumen

OWMI (Open-Weight Masked Introspection) no es un modelo de lenguaje, sino un repositorio de software y resultados experimentales para medir la introspeccion de modelos open-weight: la capacidad de un modelo de informar sobre alteraciones en su propia computacion interna. Lo desarrolla Emilio Ferrara y se publica como preprint en arXiv (2608.20569), version 2 de diciembre de 2026. El repositorio contiene la libreria de medicion `owmi/`, todos los scripts de los experimentos de la version 2 y los resultados almacenados de cada ejecucion, ademas de los numeros y figuras del articulo generados de forma reproducible.

El problema que aborda es central para la seguridad y la supervision de IA: si un modelo puede reportar de forma fiable que se ha manipulado su computacion, sus autoinformes podrian servir como senal de oversight. El diseno experimental impone una alteracion conocida (inyeccion de un vector de concepto en el flujo residual, en cabezas de atencion o en caracteristicas de un autoencoder disperso) y compara el autoinforme del modelo contra un control de direccion aleatoria calibrado para desplazar la distribucion del siguiente token tanto como la intervencion real (divergencia Jensen-Shannon en el primer token de respuesta).

Se evaluan ocho modelos de siete laboratorios, de 0,5B a 15B parametros, mas Qwen3-235B-A22B en pesos de 4 bits. La conclusion principal es que los autoinformes detectan que algo ha cambiado y donde, pero no que se ha hecho: la ventaja de un vector de concepto sobre su control impact-matched queda por debajo de 0,05 AUROC en 14 de 16 pruebas de redaccion, mientras que las sondas lineales sobre activaciones separan concepto y control con precision de hasta 0,97.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de evaluacion e interpretabilidad (libreria `owmi`), no un modelo entrenado |
| Parametros totales | No disponible (el paquete no tiene pesos de modelo propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al repositorio; los experimentos usan Qwen3-235B-A22B-GPTQ-Int4 en 4 bits |
| Idiomas soportados | No disponible (los modelos evaluados son multilingues, pero el repositorio no declara idiomas) |
| Licencia | MIT (codigo); los outputs almacenados heredan las licencias de los modelos de origen (Apache-2.0, Llama 3.1 Community License, Gemma Terms of Use, MIT) |
| Formato de pesos | No aplica; resultados en JSONL, `.npz` (activaciones de sondas) y vectores de concepto |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo base. Su componente tecnico es una libreria de medicion (intervenciones, sondas y estimadores) y un conjunto de scripts experimentales. Las intervenciones se aplican en tres tipos de sitios: el flujo residual, cabezas de atencion y caracteristicas de autoencoders dispersos (SAE). Las caracteristicas SAE de Qwen proceden de `andyrdt/saes-qwen2.5-7b-instruct` (Apache-2.0) y las de Gemma de Gemma Scope.

La innovacion metodologica de la version 2 es el control de direccion aleatoria impact-matched: una perturbacion aleatoria calibrada para igualar el desplazamiento de la distribucion del siguiente token que produce la intervencion real, medida como divergencia Jensen-Shannon en el primer token de respuesta. Ademas se incorpora un observador de la salida verbatim del modelo, sondas lineales sobre activaciones, baselines de pesos aleatorios (copias de las mismas redes con pesos aleatorios) y reporteros entrenados por fine-tuning con transferencia desde SAE. Los experimentos se ejecutaron en GPUs NVIDIA A100, A40, L40S y L4 para los modelos de 0,5B a 15B, y en dos A100-80GB para Qwen3-235B-A22B-GPTQ-Int4.

## Capacidades

- Medir la introspeccion de modelos open-weight: inyeccion de conceptos, localizacion de perturbaciones y evaluacion de autoinformes con control estadistico.
- Intervenir en el flujo residual, en cabezas de atencion y en caracteristicas SAE de modelos de 0,5B a 235B parametros.
- Comparar autoinformes contra un control impact-matched mediante divergencia Jensen-Shannon y AUROC.
- Entrenar sondas lineales que separan concepto y control (precision hasta 0,97 frente a 0,46-0,55 de sondas con etiquetas barajadas).
- Entrenar reporteros por fine-tuning que describen una intervencion concreta (100% de deteccion en el sitio entrenado frente a 0% en sham).
- Reproducir todos los numeros del articulo sin ejecutar ningun modelo: `make_numbers.py` regenera `numbers.tex` byte a byte.
- Incluye 159 prompts de benchmark (HellaSwag, MMLU, MMLU-Pro, GSM8K, WinoGrande, ARC-Challenge, GPQA, HumanEval, IFEval, MATH, MBPP) para barridos de estabilidad y formato.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar las intervenciones de `owmi/` sobre activaciones residuales o caracteristicas SAE para estudiar que informacion codifica un modelo y si es capaz de verbalizarla.
- Auditoria de seguridad de modelos open-weight: usar el protocolo de control impact-matched para comprobar si un autoinforme aporta informacion sobre la causa de una perturbacion o solo sobre su presencia y localizacion.
- Validacion de senales de oversight: evaluar si las activaciones contienen informacion que los autoinformes no recogen, mediante sondas lineales con precision conocida (hasta 0,97) frente a baselines de etiquetas barajadas.
- Reproducibilidad de resultados publicados: regenerar las tablas y figuras del preprint desde `v2/results/` sin GPU, util para revision por pares y replicacion independiente.
- Desarrollo de reporteros entrenados: fine-tuning de un modelo para que describa una intervencion concreta y verificacion de que el pipeline de scoring detecta senal genuina (100% frente a 0% en sham).
- Estudio de escalado: replicar el protocolo en modelos de mayor tamano, como el experimento con Qwen3-235B-A22B en 4 bits (1.750 ensayos), para comprobar si el escalado cambia la fidelidad de los autoinformes.
- Docencia y formacion en evaluacion de IA: usar la libreria y los resultados almacenados como material practico sobre diseno de controles y riesgo de conclusiones espurias en estudios de introspeccion.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Metrica | Resultado |
|---|---|
| Localizacion de la frase perturbada | 96% de acierto del modelo; el observador de la salida verbatim queda en azar; la direccion aleatoria impact-matched se localiza con la misma precision en 15 de 18 configuraciones |
| Ventaja de concepto sobre control (AUROC) | Por debajo de 0,05 en 14 de 16 pruebas de redaccion modelo-formato |
| Qwen3-235B, deteccion (1.750 ensayos, 4 bits) | Control impact-matched 21,4% frente a concepto 16,0%; IC de la diferencia pareada de -10,2 a -0,8 puntos |
| Qwen3-235B, nombrado estricto del concepto inyectado | 2,0% de los ensayos de concepto |
| Sondas lineales sobre activaciones | Precision hasta 0,97; sondas con etiquetas barajadas 0,46-0,55 |
| Reportero entrenado | 100% de deteccion en el sitio entrenado frente a 0% en sham |

## Requisitos de hardware

- El repositorio no requiere GPU para reproducir los numeros del articulo: basta con `numpy`, `scipy`, `scikit-learn`, `matplotlib` y `safetensors`.
- Para reejecutar experimentos con modelos de 0,5B a 15B: una sola GPU NVIDIA A100, A40, L40S o L4.
- Para Qwen3-235B-A22B-GPTQ-Int4: dos A100-80GB.
- No se especifican requisitos de VRAM por cuantizacion ni latencias o throughput, ya que el paquete no es un motor de inferencia.
- Opciones de despliegue: instalacion local con `pip install -e .` sobre la libreria `owmi/`; los scripts de lanzamiento para Slurm y Colab estan en `v2/code/owmi_v2/carc/` y `colab/`.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos evaluados | Control estadistico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWMI v2 | Repositorio de evaluacion e interpretabilidad | 8 modelos (0,5B-15B) + Qwen3-235B-A22B | Direccion aleatoria impact-matched, observador de salida, sondas, baselines de pesos aleatorios | MIT | Hugging Face, arXiv |
| SAE de Qwen2.5-7B-Instruct (`andyrdt`) | Caracteristicas SAE preentrenadas | Qwen2.5-7B-Instruct | No aplica | Apache-2.0 | Hugging Face |
| Gemma Scope | Caracteristicas SAE preentrenadas | Familia Gemma | No aplica | No disponible en la informacion | Publico |

No se dispone de datos de benchmarks comparativos con otras herramientas de evaluacion de introspeccion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse como tal; es software de medicion y un conjunto de resultados.
- Los resultados de la version 1 quedan superados por la version 2, que anade los controles; no deben citarse las conclusiones de v1 de forma aislada.
- La conclusion central es negativa: los autoinformes no superan al control impact-matched en la identificacion de la causa de la perturbacion, por lo que no deben usarse como senal fiable de oversight sin controles adicionales.
- El experimento con Qwen3-235B usa pesos en 4 bits (GPTQ-Int4), lo que puede afectar a la fidelidad de las activaciones y a la generalizacion de los resultados.
- La pregunta de GPQA se retiene por peticion de sus autores y se sustituye por un puntero y un hash SHA-256; su reconstruccion depende del split principal de GPQA.
- Los outputs almacenados en `v2/results/` estan sujetos a las licencias de los modelos de origen (Apache-2.0, Llama 3.1 Community License, Gemma Terms of Use, MIT), no solo a la MIT del codigo.
- El repositorio tiene un tamano de 0,8 GB y 37 descargas, con una unica valoracion positiva; no hay evidencia de adopcion amplia ni de revision independiente mas alla del preprint.
- No se declaran idiomas soportados ni se han publicado resultados de benchmarks de capacidad general, porque el proyecto no entrena modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emilioferrara/owmi
- Preprint arXiv: https://arxiv.org/abs/2608.20569
- SAE de Qwen2.5-7B-Instruct: https://huggingface.co/andyrdt/saes-qwen2.5-7b-instruct
- Pagina de trabajo reciente de Emilio Ferrara: http://go/v1/AZTLz0GE-xdMaxprAAES9RiBZzOY4jwRqWLfb4L9gUvqf_VOYXbrAC8vF62gyUsR5wVgyHFr8f25IP3f1dFkpV1yXdN3NfEKsRb8D5vLFBO2Gc6tGXQrVVH3Nr5G3Uutrq6vQZExJAYiM_Q43X9i4kmMQz4PRV9EDoXX8xCM-7nh1--wg02vY15hCimYwterJZSPt3l5CN2s1s7nWSkL
