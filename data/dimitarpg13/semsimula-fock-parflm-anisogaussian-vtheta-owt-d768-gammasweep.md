# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep

## Resumen
`semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep` es un paquete de investigación publicado por dimitarpg13 en Hugging Face que contiene ocho puntos de control de entrenamiento cortos (3.000 pasos cada uno) de la arquitectura FockMultiXiPARFLM, un modelo de lenguaje "conservativo" basado en mecánica lagrangiana, potencial escalar y espacio de Fock, sin bloques de atención. El objetivo de la publicación no es ofrecer un modelo listo para producción, sino documentar un barrido del coeficiente de amortiguamiento gamma (valores 0,05 a 0,50) a escala d=768 y L=16 sobre OpenWebText.

El modelo pertenece a una línea experimental de modelos de lenguaje no transformer que sustituyen la atención por dinámicas derivadas de un potencial anisotrópico gaussiano dependiente de la profundidad y regularización de acoplamiento de Fock. La relevancia es estrictamente metodológica: sirve para seleccionar el coeficiente gamma de un futuro entrenamiento completo de 100.000 pasos a esta escala, y para analizar el residuo geodésico amortiguado de las trayectorias de estados ocultos.

Conviene subrayar que el propio autor advierte de que estos puntos de control están apenas entrenados (perplejidad de validación entre aproximadamente 327 y 393) y que el diagnóstico de residuo geodésico empleado no puede detectar geodésicas en este régimen, por lo que las conclusiones geométricas absolutas están retiradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM (no transformer, sin bloque de atencion): modelo de lenguaje conservativo con potencial escalar anisotropico gaussiano dependiente de la profundidad, espacio de Fock, canales xi multiples, registros virtuales y residual geodesico; se declara geometria riemanniana y metrica de Jacobi |
| Parametros totales | no disponible (el repositorio ocupa 21,6 GB, pero no se indica el recuento de parametros) |
| Parametros activos | no disponible (no se declara que sea MoE; se menciona enrutamiento disperso como etiqueta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los puntos de control se distribuyen en PyTorch completo) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (libreria declarada: pytorch); no se indica safetensors ni GGUF |

Profundidad y anchura declaradas en la model card: d=768 y L=16. Cada uno de los ocho puntos de control corresponde a un valor de gamma en {0,05; 0,10; 0,15; 0,20; 0,25; 0,30; 0,40; 0,50}.

## Arquitectura y entrenamiento
La arquitectura es una variante experimental de PARFLM (Fock-PARFLM v2.1) que prescinde por completo de bloques de atención. Cada capa se plantea como un paso dinámico en un potencial escalar V_theta anisotrópico gaussiano (mezcla gaussiana acotada, con precisión de rango bajo) condicionado por la profundidad y por múltiples contextos. El modelo incorpora un canal inverso, control de conservatividad, enrutamiento disperso y una formulación en espacio de Fock con regularización de acoplamiento. El gradiente del potencial es analítico, lo que permite calcular fuerzas y momentos sin diferenciación automática a través de una métrica aprendida.

El entrenamiento se realizó sobre OpenWebText (split de validación usado para evaluar) con solo 3.000 pasos por punto de control en el barrido de gamma, a escala d=768 y L=16. Se trata, por tanto, de un barrido diagnóstico y no de un modelo entrenado hasta convergencia; el propio autor lo describe como "apenas entrenado". No se informa del número de tokens procesados, de la composición detallada del dataset ni de fases de RLHF o DPO. Sí se documenta un diagnóstico cerrado de residuo geodésico amortiguado basado en el tensor de Christoffel y el término de amortiguamiento, cuya calibración posterior reveló defectos (omisión del término de reparametrización y congelación de la energía en la capa 0).

## Capacidades
- Generacion de texto autorregresiva en ingles (pipeline declarado: text-generation).
- Modelado de lenguaje probabilístico evaluado mediante perplejidad; no se publican evaluaciones de tareas downstream.
- Arquitectura con gradiente analitico del potencial y enrutamiento disperso, orientada a interpretabilidad y control de conservatividad.
- Se declara soporte conceptual de registros virtuales, canal inverso y residual geodesico sobre metrica de Jacobi.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: limitadas al ingles segun la metadato de idioma.

## Casos de uso
- Seleccion de hiperparametros de amortiguamiento: el paquete permite comparar ocho valores de gamma bajo la misma configuracion (d=768, L=16) y fijar el mejor candidato antes de un entrenamiento largo de 100.000 pasos.
- Investigacion en arquitecturas sin atencion: sirve como referencia reproducible para estudiar modelos de lenguaje basados en potenciales y dinamicas lagrangianas frente a transformers.
- Analisis de interpretabilidad geometrica: las trayectorias de estados ocultos pueden analizarse con el diagnostico de residuo geodésico amortiguado para comparar cuanto se aleja cada punto de control del comportamiento geodésico ideal.
- Estudio de modelos energy-based aplicados a texto: sirve para examinar formulaciones de potencial acotado con gradiente analitico en lugar de funciones de energia aprendidas por red discriminadora.
- Linea base academica para comparativas de perplejidad en OpenWebText a escala d=768, con la cautela de que los modelos no estan completamente entrenados.
- Prototipado de tecnicas de precision de rango bajo y mezclas gaussianas como parametrizacion de potencial en modelos generativos.
- Estudio de estabilidad numerica del integrador y del diagnostico: el paquete incluye datos para contrastar el comportamiento del residuo geodésico frente a la disipacion real de cada checkpoint.

## Benchmarks y rendimiento
Los unicos resultados disponibles son los declarados por el autor en el model-index y en la model card, sin verificacion independiente:

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| OpenWebText (validacion) | Perplejidad | 326,97 | Mejor de los 8 candidatos del barrido de gamma (gamma=0,05); 3.000 pasos, modelo no completamente entrenado; verificado: falso |
| OpenWebText (validacion) | Rango de perplejidad del barrido | 327 a 393 | Segun la correccion de la model card (3.000 pasos) |
| Diagnostico de residuo geodesico amortiguado R-barra | Rango medido | 1,281 a 3,579 | 0 de 8 puntos de control por debajo del valor nulo; todos por encima |
| Barrido de gamma | Minimo de perplejidad y de R-barra | gamma = 0,050 | Optimo en el borde del rango probado (no interior) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. Con d=768 y L=16 el modelo es sustancial, pero no se especifica el numero de parametros ni el regimen de memoria; el repositorio ocupa 21,6 GB, lo que da una cota superior del almacenamiento de los ocho puntos de control.
- GPU recomendadas: no disponible. Dado el caracter experimental y la ausencia de datos de inferencia, no hay recomendacion oficial; en la practica se requeririan GPU con suficiente memoria para cargar un checkpoint de PyTorch del tamano indicado (A100/H100 o similares de datacenter si el checkpoint individual se acerca a los 2-3 GB).
- GPU de consumo: no disponible; no se puede confirmar que quepa en RTX 4090 o inferiores sin conocer el recuento de parametros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo depende del codigo propio de la arquitectura FockMultiXiPARFLM y de sus modulos personalizados, por lo que no es probable que funcione en runtimes genericos sin portar la implementacion.
- Latencia y throughput: no disponible.
- Restricciones practicas: el modelo requiere el codigo de la arquitectura (referenciado en el repositorio de GitHub del autor) para cargar y ejecutar los pesos.

## Comparativa con modelos similares
No hay modelos comparables claramente identificados en la misma categoria (modelos de lenguaje conservativos sin atencion a escala d=768). Como referencia interna de la misma linea:

| Modelo | Escala | Pasos | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (gamma sweep) | d=768, L=16 | 3.000 por checkpoint | 326,97 (mejor, gamma=0,05) | CC BY 4.0 | Puntos de control completos |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | d=384 | 3.000 | no disponible | CC BY 4.0 | Disponible |
| Fock-PARFLM conservativo (CfC+BAOAB) | d=384, L=2 | 32.500 | no disponible | no disponible | Referenciado en notas del autor |

Comparativa con transformers convencionales: no disponible, ya que no se ofrecen resultados en benchmarks comunes ni se identifica un punto de comparacion equivalente.

## Limitaciones y advertencias
- Modelo no entrenado completamente: todos los puntos de control son de 3.000 pasos, con perplejidad de validacion entre 327 y 393. No debe usarse como modelo de produccion.
- El diagnostico de residuo geodesico no detecta geodesicas en este regimen: el autor retira cualquier lectura que interprete el barrido como demostracion de trayectorias geodesicas. El valor nulo se supera en los 8 puntos de control (R-barra entre 1,281 y 3,579).
- Defectos conocidos del diagnostico: se omite el termino de reparametrizacion de la ecuacion de geodésica y la energia se congela en la capa 0; el valor de gamma_geo cercano a 0,96-0,98 se atribuye a un artefacto del diagnostico, no a los modelos.
- El minimo de perplejidad y el minimo de R-barra coinciden en el borde del rango probado (gamma=0,050), por lo que no se ha encontrado un optimo interior; el rango optimo real puede quedar fuera del barrido.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset OpenWebText procede de la web y arrastra sesgos conocidos.
- Riesgo de alucinacion: alto en modelos apenas entrenados; no se ha medido.
- Idiomas: solo ingles; sin soporte multilingue.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero el modelo es experimental y no se ofrece garantia de idoneidad.
- Dependencia de codigo propio: la arquitectura FockMultiXiPARFLM no es compatible con bibliotecas de inferencia estandar sin portarla.
- No se dispone de informacion sobre longitud de contexto, cuantizacion, parametros totales ni requisitos de memoria, lo que dificulta estimar costes de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Barrido a d=384 en la misma linea: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Arquitectura base (depth-conditioned anisotropic Gaussian V_theta con regularizacion de Fock): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Script de calibracion del residuo geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas sobre experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
