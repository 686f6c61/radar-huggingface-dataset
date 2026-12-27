# alinalabaz/microduck-tug-rating-v80

## Resumen
`alinalabaz/microduck-tug-rating-v80` es una política neuronal empaquetada en un único archivo ONNX para la competición de Tug of War de la Microduck Arena, un entorno de simulación de robótica. El modelo recibe 61 observaciones y emite 14 acciones discretas, y se publica como entrada de arena (`microduck-policy`, `microduck-arena`) de la comunidad, no como controlador válido para un robot físico. Está etiquetado como `merge`: combina pesos y cintas de acción procedentes de varios modelos publicados por `jrubiosainz`, `DenRakEiw` y `rumezhak`.

La variante `v80` es un "remix" de la `v79` del propio autor: la red subyacente es idéntica a la de `v79` (misma respuesta para la misma entrada), pero las cuatro eliminatorias de clasificación (seeds 1 a 4) parten ahora de las cintas publicadas de `jrubiosainz/microduck-tug-r423`, con mejoras locales de búsqueda que aportan entre 0,00000 y 0,0059 cm. En liga de copa, al sortearse una semilla secreta, ninguna cinta se activa y juega la red afinada por refuerzo.

Su relevancia es acotada pero clara para quien sigue la arena: documenta el estado del arte interno en la métrica de distancia de arranque (169,044461 cm frente a 169,027895 de `v79` y 169,043268 del líder publicado al construirlo) y muestra el mecanismo de iteración colaborativa entre autores de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política en formato ONNX (61 entradas, 14 salidas); arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible (la model card menciona cuatro capas modificadas por el ajuste fino, sin número de parámetros) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX; el repo figura con 0,0 GB) |
| Idiomas soportados | No aplica / no disponible (política de control, no modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX, un solo archivo |

## Arquitectura y entrenamiento
El paquete combina dos componentes. Por un lado, cinco cintas de acciones en bucle abierto correspondientes a las eliminatorias de clasificación: la política reconoce el inicio de una eliminatoria a partir de los ángulos de las articulaciones de la pose inicial y reproduce la cinta de esa semilla, indexada por la acción emitida en el paso anterior. Por otro, la red neuronal propiamente dicha, empleada desde el primer paso en cualquier otra eliminatoria (todas las de copa).

Esa red es heredera de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. El autor la afinó mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas (con `tug-rating-v7` a `v19` correspondiendo a la primera de ellas y esta `v80` a la séptima). El ajuste movió las cuatro capas ligeramente, sin que ningún peso variase más de 0,09, y dejó intacto el normalizador de observaciones. Las cintas de clasificación provienen de grabaciones de `jrubiosainz/microduck-tug-r423-90688ebe@8fbb3f11` (ejecución publicada el 2026-12-27T17:28:52Z y mejorada por búsqueda local). No se detalla tamaño de dataset, composición de datos ni elaboración previa al refuerzo.

## Capacidades
- Política de control en simulación para la prueba Tug of War de la Microduck Arena; no es un modelo generativo ni de conversación.
- Reconocimiento de la pose inicial de las eliminatorias de clasificación para seleccionar y reproducir la cinta de acciones correspondiente a cada semilla.
- Ejecución de la red afínada por refuerzo en eliminatorias de copa, donde la semilla aleatoria secreta impide que se dispare ninguna cinta.
- Salida de 14 acciones a partir de 61 observaciones por paso, integrable en bucle de control dentro del simulador.
- No dispone de tool calling, razonamiento multietapa, visión, audio ni capacidades multilingües.

## Casos de uso
- Participación en eliminatorias de la Microduck Arena: inscribir la política como entry de la competición y dejarla competir en las eliminatorias de clasificación y de copa del entorno simulado.
- Referencia de comportamiento en el ranking de la arena: comparar sus 169,044461 cm de métrica con `tug-rating-v79` y con `microduck-tug-r423-90688ebe` para valorar mejoras del orden de 0,0166 cm.
- Reutilización de las cintas de clasificación: extraer las cinco cintas como trayectorias de referencia en bucle abierto para estudios de control repetible en entornos con poses iniciales fijas.
- Iteración comunitaria sobre políticas existentes: partir de esta red para nuevas rondas de ajuste por refuerzo o de búsqueda local, como han hecho los autores citados con sus propias variantes.
- Prueba de infraestructura ONNX de 61 a 14: usar el archivo como caso mínimo para validar inferencia ONNX en CPU y en aceleradores antes de desplegar políticas mayores.
- Instrucción y experimentación en robótica simulada: emplear la familia `microduck` como banco de pruebas para entender el ajuste fino por RL de políticas pequeñas en tareas físicas simuladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos números aportados son internos a la competición:

| Métrica | Valor |
|---|---|
| Distancia de arranque en clasificación (este modelo) | 169,044461 cm |
| `tug-rating-v79` (autor) | 169,027895 cm |
| `microduck-tug-r423-90688ebe` (líder al construirse) | 169,043268 cm |
| Ganancia de búsqueda local sobre las cintas base | 0,00000 a 0,0059 cm |
| Mejora máxima por pesos en el ajuste fino | 0,09 |

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio figura con 0,0 GB y el artefacto es un único ONNX de 61 a 14 dimensiones, por lo que previsiblemente entra en memoria de CPU.
- GPU recomendadas: no disponible; el autor cita ejecuciones previas sobre AMD ROCm (`microduck-tug-cup7-rocm`), pero la model card no especifica hardware.
- Cabe en GPU de consumo: sí, por el tamaño declarado (0,0 GB), aunque no hay confirmación explícita en la información.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, ONNX Runtime ROCm/CUDA) dentro del contrato de la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Descripción | Métrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v80` | Remix propio de la red de `v79` con cintas de `jrubiosainz` | 169,044461 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v79` | Versión previa del mismo autor | 169,027895 cm | No disponible | Referenciado en la model card |
| `jrubiosainz/microduck-tug-r423-90688ebe` | Líder de la arena al construirse este modelo | 169,043268 cm | No disponible | Hugging Face (referencia externa) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida del ajuste por refuerzo | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Sólo para simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Licencia no indicada: no puede asumirse permiso de uso comercial sin consultar al autor.
- Sin números de parámetros, cuantizaciones, idiomas ni documentos de entrenamiento; la información disponible es muy parcial.
- La mejora de las cintas de clasificación frente a las base es marginal (hasta 0,0059 cm), por lo que el comportamiento en bucle abierto no debe sobreinterpretarse.
- En eliminatorias de copa la red es funcionalmente idéntica a la de `v79`, de modo que la ventaja reportada se concentra en cinco semillas concretas de clasificación.
- Riesgo de sobreajuste a las condiciones exactas del simulador y a las poses iniciales concretas de las eliminatorias de clasificación.
- Ausencia total de validación externa, métricas de referencia o revisión: sólo el autor reporta los resultados.
- Sesgos no evaluables por tratarse de una política numérica sin datos descriptivos asociados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v80
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base principal de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Líder de referencia para las cintas: https://huggingface.co/jrubiosainz/microduck-tug-r423-90688ebe
- Origen de la habilidad de tirón: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Variantes ROCm: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
