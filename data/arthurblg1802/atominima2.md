# arthurblg1802/AtoMinima2

## Resumen

AtoMinima2 es un artefacto experimental publicado por el usuario arthurblg1802 en Hugging Face. Se presenta explicitamente como un "modelo de lenguaje a nivel de caracter de 1 parametro" y como un "artefacto de juguete, no un modelo usable". No es un modelo de lenguaje en el sentido convencional: no genera texto coherente ni resuelve tareas reales.

Tecnicamente, el modelo implementa un bigrama de caracteres sobre un vocabulario de dos simbolos (espacio y `<unk>`, que absorbe cualquier otro caracter). Toda la "red" consiste en un unico escalar `w = 0.25`, que define una matriz de logits 2x2 de la forma `w · [[1, -1], [-1, 1]]`. El modelo solo puede expresar una preferencia por repetir la misma clase de simbolo o por alternarla, con una confianza fija.

Su relevancia es exclusivamente pedagogica o de trazabilidad: sirve como ejemplo minimo de un modelo entrenado con un paso de Adam y evaluado con lm-eval, y como caso extremo para probar pipelines de evaluacion o herramientas de carga de safetensors. No debe considerarse una base para ninguna aplicacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bigrama de caracteres con logits factorizados (matriz 2x2 escalada por un unico escalar) |
| Parametros totales | 1 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo no tiene mecanismo de contexto; opera sobre pares de simbolos) |
| Tipos de cuantizacion | no disponible (un unico escalar en safetensors; la cuantizacion no aplica) |
| Idiomas soportados | no disponible (vocabulario de 2 simbolos: espacio y `<unk>`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), mas `vocab.json`, `config.json` y `model.py` |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal convencional. Se trata de un bigrama de caracteres con un vocabulario de dos simbolos: el espacio se mapea al indice 1 y cualquier otro caracter al indice 0 (`<unk>`). Los logits se calculan como `logits(t, v) = w · s[t] · s[v]`, con `s = [1, -1]`, lo que equivale a la matriz `w · [[1, -1], [-1, 1]]`. El unico parametro aprendido es el escalar `w`, que en el checkpoint publicado vale 0.25.

El entrenamiento consistio en un unico paso de Adam con tasa de aprendizaje 0.5 y perdida de entropia cruzada sobre un solo token con sigo mismo como objetivo. El total de datos vistos es un token. No hay RLHF, DPO, ni ninguna otra etapa de alineamiento. No existe innovacion tecnica destacable: el interes del artefacto es precisamente su minimalidad.

## Capacidades

- Generacion de texto: no disponible; el modelo solo produce distribuciones sobre dos simbolos y no genera secuencias coherentes.
- Razonamiento, codigo y matematicas: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el vocabulario cubre unicamente espacio y `<unk>`.
- Capacidad especial: calculo de log-verosimilitudes sobre pares de simbolos, util como ejemplo minimo de inferencia con safetensors y PyTorch.

## Casos de uso

- Docencia y material didactico: sirve para ilustrar que es un parametro, como se carga un safetensors y como se calcula una log-verosimilitud, sin la complejidad de un transformer.
- Pruebas de pipelines de evaluacion: permite validar que un harness como lm-eval 0.4.13 ejecuta tareas y produce numeros, aunque estos no reflejen capacidad real.
- Test de integracion de herramientas de carga: util para comprobar que un cargador de safetensors, un wrapper de `model.py` o un script de descarga funcionan con un checkpoint de 1 parametro.
- Verificacion de reproducibilidad: el modelo es determinista y trivial de recalcular, por lo que sirve como caso de referencia en pruebas de regresion de infraestructura.
- Ejemplo de licencia y metadatos: util para probar flujos de publicacion en Hugging Face con licencia MIT y tags personalizados.
- Contraejemplo en articulos o charlas: permite mostrar de forma concreta por que un modelo de 1 parametro no es un modelo de lenguaje utilizable y que significan los resultados cercanos al azar en benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (lm-eval 0.4.13, zero-shot `acc_norm`, splits completos):

| Tarea | Precision |
|---|---|
| HellaSwag | 27.39 |
| ARC-Easy | 26.39 |
| ARC-Challenge | 27.05 |
| PIQA | 53.05 |

El azar es 25 en las tareas de cuatro opciones y 50 en PIQA. El propio autor indica que la puntuacion varia unas decimas entre valores vecinos de `w` y que no hay capacidad real detras de estos numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el checkpoint ocupa 0.0 GB y el calculo cabe en cualquier dispositivo.
- GPU recomendadas: no aplica; cualquier CPU es suficiente. Una GPU no aporta ventaja medible.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU o en un microcontrolador con PyTorch.
- Opciones de despliegue: no es compatible con `transformers` (no hay clase de modelo); se ejecuta con PyTorch y safetensors directamente, o mediante el `model.py` incluido. vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles; el coste es el de una multiplicacion de matrices 2x2 y una operacion `log_softmax`.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de 1 parametro con proposito equivalente en la informacion proporcionada; las alternativas habituales (modelos de caracteres o bigramas) tienen ordenes de magnitud mas parametros y no son directamente equiparables.

## Limitaciones y advertencias

- No es un modelo usable: el propio autor lo describe como artefacto de juguete.
- No genera texto coherente; solo expresa preferencia por repetir o alternar clases de simbolos.
- Vocabulario de dos simbolos: cualquier caracter distinto del espacio se colapsa en `<unk>`.
- Sin contexto: no hay ventana de contexto ni mecanismo de atencion.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero cualquier interpretacion de sus salidas como lenguaje es erronea.
- Resultados de benchmarks cercanos al azar; no deben citarse como evidencia de capacidad.
- Licencia MIT: permite uso comercial y modificacion, pero el valor practico del artefacto es nulo.
- Advertencia para produccion: no desplegar en ningun sistema que espere un modelo de lenguaje funcional.

## Enlaces

- Hugging Face: https://huggingface.co/arthurblg1802/AtoMinima2
- Repositorio de lm-eval (herramienta de evaluacion citada): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
