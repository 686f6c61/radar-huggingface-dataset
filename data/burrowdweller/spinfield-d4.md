# burrowdweller/spinfield-d4

## Resumen

`spinfield-d4` es un modelo de razonamiento espacial 2D en rejilla desarrollado por el usuario de Hugging Face `burrowdweller`, publicado bajo licencia MIT. Con solo 140K-182K parámetros, aborda un problema concreto: la generalización de redes neuronales convencionales a rejillas de tamaño variable y a transformaciones geométricas (rotaciones, reflexiones, ampliaciones), algo que falla en ViTs (por el uso de coordenadas posicionales) y en CNN (por su profundidad local fija).

La propuesta técnica es un campo de espines 3D por celda que evoluciona mediante precesión de Cayley en SO(3) y amortiguación de Gilbert (Möbius/Lorentz boost en SO⁺(3,1)), con operadores espaciales equivariantes a las 8 simetrías del cuadrado y sin coordenadas (x, y). Las características geométricas (vecindad, bordes, componentes conexas, simetría de reflexión y rayos de línea de visión en 8 direcciones que se detienen en muros) se calculan en un kernel Triton propio, 29,3 veces más rápido que en PyTorch.

Es relevante ahora por sus resultados declarados en ARC-AGI-1/evaluation: 55/400 Pass@2 (13,75 %) en el conjunto completo y 39/130 (30,0 %) en puzles de forma variable, con una tasa de acierto de forma de salida del 100 % (105/105) en los 105 puzles de forma variable cubiertos por su puente geométrico sin pesos aprendidos. Es un modelo de investigación, no un modelo de lenguaje: no hay información sobre idiomas, tool calling ni contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo de espines 3D por celda (Attractor network sobre S²) con operadores espaciales equivariantes a D4; precesión de Cayley SO(3) y amortiguación de Gilbert (Möbius / SO⁺(3,1)) |
| Parametros totales | 140K-182K (rango declarado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre rejillas H×W arbitrarias, incluidas 1×1; se declara generalización a rejillas casi 6 veces mayores que las de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32 según la model card) |
| Idiomas soportados | no disponible (modelo de rejillas, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card no detalla safetensors ni GGUF; librería declarada: PyTorch) |

## Arquitectura y entrenamiento

El modelo representa cada celda de la rejilla como un espín unitario en S² y aplica ticks físicos repetidos: precesión acotada mediante parametrización de Cayley en SO(3) y relajación hacia un equilibrio mediante amortiguación de Gilbert con boost de Lorentz (Möbius) en SO⁺(3,1). Cada tick conserva la norma del espín sin llamadas a `sin`/`cos`. El número de ticks es configurable en inferencia (de T = 8 a T = 48), lo que permite "pensar más" en tableros grandes sin degradar la respuesta. Los operadores espaciales agregan de forma simétrica las 4 direcciones cardinales y las 4 diagonales, por lo que una rotación o reflexión de la entrada produce exactamente la salida rotada o reflejada (precisión declarada de ~1e-7 en FP32 sobre CPU y <1e-4 en GPU).

Junto al núcleo (`CayleyMobiusLLGCore`) existen dos redes: `SpinFieldARCObjNet` y `SpinFieldARCBridgeNet`. La segunda implementa un puente geométrico de 0 pesos aprendidos (`spinfield_d4/bridge.py`) que proyecta la entrada sobre el lienzo de salida exacto (H_out, W_out) a partir de los pares de demostración, sin fuga de test y sin DSL. Las reglas detectadas incluyen escalado/mosaico, división por líneas separadoras o reducción entera, recorte de objeto o lienzo de tamaño constante, y transporte de coordenadas (compresión por longitud de tramo u ocupación, desenmascarado de órbitas de simetría, escalado dinámico por conteo de colores, concatenación de paneles y redimensionado afín o semi-constante). El kernel Triton propio (`29,3×` más rápido que PyTorch) precalcula vecindad, bordes, adyacencia de mismo color, topología de componentes conexas, rango de frecuencia de color, simetría de reflexión, interacciones globales ponderadas por distancia (1/√(1+r²)) y rayos en 8 direcciones que se detienen al chocar con muros.

No hay información disponible sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje. En v0.4.1 se añade `renormalize=True`, que corrige la longitud del espín en FP32 tras cada paso de Möbius para eliminar deriva radial acumulada; para 8 o más ticks se recomienda un tope de amortiguación menor, por ejemplo `SpinFieldARCObjNet(n_ticks=16, gam_max=1.0)`. El rango soportado de `gam_max` es [0,05; 1,5] y el valor por defecto es 1,5. Los resultados ARC publicados corresponden a v0.4.0, por lo que las trayectorias de entrenamiento no tienen por qué ser idénticas bit a bit.

## Capacidades

- Razonamiento espacial 2D sobre rejillas de colores, en rejillas de forma fija y de forma variable.
- Detección implícita de objetos, muros, rayos de luz, simetría y geometría de lienzo, sin coordenadas posicionales.
- Equivarianza exacta a las 8 simetrías del cuadrado (rotaciones y reflexiones), con salidas transformadas de forma coherente.
- Generalización a tamaños de rejilla no vistos, incluida 1×1, y a rejillas casi 6 veces mayores que las de entrenamiento.
- Transporte de coordenadas sin pesos aprendidos: mosaico, escalado, división, recorte, compresión por longitud de tramo u ocupación, desenmascarado de órbitas de simetría, escalado por conteo de colores y concatenación de paneles.
- Ajuste del número de ticks en inferencia (T = 8 a 48) como cómputo test-time adaptativo.
- No hay información disponible sobre generación de texto, tool calling, function calling, uso de agentes, multilingüismo, visión natural, audio ni modo de razonamiento textual.

## Casos de uso

- Evaluación de razonamiento abstracto en ARC-AGI-1: el modelo se ejecuta sobre los pares de demostración de cada puzle y produce la rejilla de salida; sirve como referencia de un enfoque alternativo a transformers y CNN con muy pocos parámetros (140K-182K).
- Investigación en equivarianza geométrica: por su construcción sin coordenadas y con agregación simétrica sobre 8 direcciones, es adecuado para estudiar empíricamente la equivarianza exacta a D4 y su tolerancia numérica (~1e-7 en CPU, <1e-4 en GPU).
- Reconstrucción de pipelines de visión sobre rejillas de tamaño variable: el puente `build_bridge_views` permite proyectar entradas de forma arbitraria sobre el lienzo objetivo sin entrenar pesos adicionales, útil para preprocesar puzles heterogéneos en un banco de pruebas.
- Aceleración mediante kernel Triton: el cálculo de características geométricas (línea de visión en 8 direcciones, componentes conexas, simetría) en un único kernel Triton es reutilizable en pipelines de características de rejilla donde se necesite un factor declarado de 29,3× frente a PyTorch.
- Cómputo adaptativo en inferencia: el ajuste de ticks (T = 8 a 48) permite gastar más cómputo en tableros grandes sin reentrenar, útil en experimentos de escalado de test-time compute.
- Estudio de dinámicas de espín y atractores: el núcleo `CayleyMobiusLLGCore` con renormalización FP32 y amortiguación acotada puede emplearse como banco de pruebas para redes de atractores sobre S².
- Comparación de metodologías en puzles de forma variable: el subconjunto de 130 puzles de forma variable de ARC-AGI-1/evaluation, con una precisión de forma de salida declarada del 100 % en los 105 puzles cubiertos, sirve para comparar enfoques de transporte geométrico frente a modelos con DSL o pesos aprendidos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-AGI-1/evaluation (completo, 400 puzles) | 55/400 Pass@2 (13,75 %) | Versión v0.4.0 |
| ARC-AGI-1/evaluation (forma variable, 130 puzles) | 39/130 (30,0 %) | Versión v0.4.0 |
| Precisión de forma de salida en forma variable | 105/105 (100,0 %) | Sobre 105 de los 130 puzles de forma variable; puente de 0 pesos |
| Cobertura del puente geométrico | 105/130 (80,8 %) | Ampliado desde 90/130 (69,2 %) en v0.4.0 |
| Aceleración del kernel de características | 29,3× frente a PyTorch | Kernel Triton propio |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, por no tratarse de un modelo de lenguaje. Tampoco hay resultados desglosados por puzle ni comparativas numéricas frente a otros modelos ARC en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 140K-182K parámetros y inferencia en FP32, el peso de los parámetros es inferior a 1 MB, por lo que el consumo dominado por activaciones y vistas de puente escala con el tamaño de rejilla y el número de ticks.
- GPU recomendadas: no se especifican modelos concretos. El kernel Triton exige GPU compatible con Triton; los resultados de equivarianza se citan para CPU (FP32, ~1e-7) y GPU (<1e-4).
- GPU de consumo: cabe con holgura en cualquier GPU de consumo con soporte Triton, dado el tamaño de parámetros; no se publican cifras de VRAM ni de latencia.
- Opciones de despliegue: PyTorch como librería declarada; no hay información sobre vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de rejillas sin interfaz de texto. El cálculo de características requiere Triton.
- Latencia y throughput: no disponibles; solo se declara la aceleración relativa de 29,3× del kernel Triton frente a la implementación en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `burrowdweller/spinfield-d4` | 140K-182K | Rejillas H×W arbitrarias, incluida 1×1 | 55/400 Pass@2 (13,75 %) en ARC-AGI-1/evaluation; 39/130 (30,0 %) en forma variable | MIT | Hugging Face, 0 descargas, 0 likes |
| `burrowdweller/spinfield-zero` (SpinFieldZero) | no disponible | Rejillas de ajedrez (según la model card) | no disponible | no disponible | Hugging Face, enlazado desde la model card |
| ViT (familia) | no disponible en la información | Rejilla con coordenadas posicionales | La model card indica fallos al desplazar fuentes de luz o ampliar la rejilla | no disponible | no disponible |
| ResNet (familia CNN) | no disponible en la información | Filtros locales 3×3 de profundidad fija | La model card indica incapacidad de trazar corredores o rayos largos en una pasada | no disponible | no disponible |
| Modelos de rejilla de forma fija | no disponible en la información | Solo entrada y salida de igual forma | 0 % por defecto en los 130 puzles de forma variable | no disponible | no disponible |

Las alternativas ViT, ResNet y de forma fija se describen cualitativamente en la model card del autor, sin cifras propias ni referencias verificables en la información disponible; los datos de `spinfield-zero` tampoco se detallan más allá de su enlace.

## Limitaciones y advertencias

- Es un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación externa de los resultados.
- Los resultados ARC citados (55/400 y 39/130) corresponden a v0.4.0; la versión v0.4.1 introduce renormalización FP32 y la model card advierte de que las trayectorias de entrenamiento pueden no ser idénticas bit a bit.
- La renormalización corrige deriva radial acumulada, no gradientes tangenciales grandes; con 8 o más ticks se recomienda bajar `gam_max` (por ejemplo a 1,0). La model card detalla factores de amplificación de error de norma al cuadrado de 4,84 y 23,43 en x = 0,75 sin la protección.
- El puente de forma variable cubre 105 de los 130 puzles de forma variable (80,8 %); los 25 restantes no están cubiertos por las reglas T1-T5 declaradas.
- Es un modelo de rejillas 2D, no de lenguaje: no hay idiomas soportados, ni contexto textual, ni tool calling, ni capacidad de agente.
- No se informa de sesgos, tasas de alucinación ni evaluación fuera de ARC-AGI-1/evaluation.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte; no se indica el origen de los datos de entrenamiento ni posibles restricciones derivadas de los mismos.
- El despliegue depende de Triton para el cálculo de características; no se documentan alternativas en CPU ni requisitos mínimos de versión.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-d4
- Modelo relacionado enlazado en la model card: https://huggingface.co/burrowdweller/spinfield-zero
- Benchmarks/paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible (la model card menciona el módulo `spinfield_d4/bridge.py`, sin URL)
- Demo: no disponible
